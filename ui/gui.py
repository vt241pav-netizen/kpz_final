"""
Графічний інтерфейс користувача (Tkinter)
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from models.player import HumanPlayer, Dealer
from game.engine import GameEngine
from constants import GameConstants, GameAction

class BlackJackGUI:
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("BlackJack Pro")
        self.root.geometry("1024x768")
        self.root.configure(bg='#1a4d2e')
        
        self._player: Optional[HumanPlayer] = None
        self._dealer: Optional[Dealer] = None
        self._engine: Optional[GameEngine] = None
        
        self._setup_ui()
    
    def _setup_ui(self):

        self.dealer_frame = tk.Frame(self.root, bg='#1a4d2e')
        self.dealer_frame.pack(pady=20)
        
        self.dealer_label = tk.Label(
            self.dealer_frame, 
            text="ДИЛЕР",
            font=('Arial', 16, 'bold'),
            bg='#1a4d2e',
            fg='white'
        )
        self.dealer_label.pack()
        
        self.dealer_cards_frame = tk.Frame(self.dealer_frame, bg='#1a4d2e')
        self.dealer_cards_frame.pack()
        
        self.player_frame = tk.Frame(self.root, bg='#1a4d2e')
        self.player_frame.pack(pady=20)
        
        self.player_label = tk.Label(
            self.player_frame,
            text="ГРАВЕЦЬ",
            font=('Arial', 16, 'bold'),
            bg='#1a4d2e',
            fg='white'
        )
        self.player_label.pack()
        
        self.player_cards_frame = tk.Frame(self.player_frame, bg='#1a4d2e')
        self.player_cards_frame.pack()
        
        self.info_frame = tk.Frame(self.root, bg='#1a4d2e')
        self.info_frame.pack(pady=10)
        
        self.balance_label = tk.Label(
            self.info_frame,
            text="Баланс: $0",
            font=('Arial', 14),
            bg='#1a4d2e',
            fg='#ffd700'
        )
        self.balance_label.pack()
        
        self.message_label = tk.Label(
            self.info_frame,
            text="",
            font=('Arial', 12),
            bg='#1a4d2e',
            fg='white'
        )
        self.message_label.pack()
        
        self.actions_frame = tk.Frame(self.root, bg='#1a4d2e')
        self.actions_frame.pack(pady=20)
        
        self.hit_btn = tk.Button(
            self.actions_frame,
            text="HIT (Взяти)",
            font=('Arial', 14, 'bold'),
            bg='#ff6600',
            fg='white',
            padx=20,
            pady=10,
            command=self._hit
        )
        self.hit_btn.pack(side=tk.LEFT, padx=10)
        
        self.stand_btn = tk.Button(
            self.actions_frame,
            text="STAND (Стоп)",
            font=('Arial', 14, 'bold'),
            bg='#333333',
            fg='white',
            padx=20,
            pady=10,
            command=self._stand
        )
        self.stand_btn.pack(side=tk.LEFT, padx=10)
        
        self.bet_frame = tk.Frame(self.root, bg='#1a4d2e')
        self.bet_frame.pack(pady=20)
        
        self.bet_entry = tk.Entry(
            self.bet_frame,
            font=('Arial', 14),
            width=10
        )
        self.bet_entry.pack(side=tk.LEFT, padx=10)
        
        self.bet_btn = tk.Button(
            self.bet_frame,
            text="ЗРОБИТИ СТАВКУ",
            font=('Arial', 12, 'bold'),
            bg='#ffd700',
            fg='black',
            padx=15,
            pady=5,
            command=self._place_bet
        )
        self.bet_btn.pack(side=tk.LEFT, padx=10)
        
        self.stats_frame = tk.Frame(self.root, bg='#1a4d2e')
        self.stats_frame.pack(pady=10)
        
        self.stats_label = tk.Label(
            self.stats_frame,
            text="Статистика: Виграшів: 0 | Програшів: 0",
            font=('Arial', 10),
            bg='#1a4d2e',
            fg='#cccccc'
        )
        self.stats_label.pack()
        
        self._waiting_for_bet = True
    
    def _place_bet(self):
        try:
            bet = int(self.bet_entry.get())
            if self._engine.place_bet(bet):
                self._waiting_for_bet = False
                self.message_label.config(text=f"Ставка ${bet} прийнята!")
                self._start_round()
            else:
                self.message_label.config(text=self._engine.state.message)
        except ValueError:
            self.message_label.config(text="Введіть число!")
    
    def _start_round(self):
        self._engine.deal_initial_cards()
        self._update_display()
        
        result = self._engine.check_blackjack()
        if result:
            self._end_round(result)
    
    def _hit(self):
        if self._waiting_for_bet:
            return
        
        is_active, message = self._engine.player_hit()
        self.message_label.config(text=message)
        self._update_display()
        
        if not is_active:
            self._dealer_turn()
    
    def _stand(self):
        if self._waiting_for_bet:
            return
        
        self.message_label.config(text="Ви зупинилися")
        self._dealer_turn()
    
    def _dealer_turn(self):
        self._engine.dealer_turn()
        self._update_display(show_all=True)
        
        result = self._engine.determine_winner()
        self._end_round(result)
    
    def _end_round(self, result: str):
        messages = {
            "win": "🎉 ВИ ВИГРАЛИ!",
            "loss": "💔 ВИ ПРОГРАЛИ!",
            "push": "🤝 НІЧИЯ!",
            "blackjack": "🎰 BLACKJACK!"
        }
        
        self.message_label.config(text=messages.get(result, result))
        self._update_balance_display()
        self._update_stats()
        
        self._waiting_for_bet = True
        
        if self._engine.is_game_over():
            messagebox.showinfo("Гра завершена", f"Гра закінчена! Фінальний баланс: ${self._player.balance}")
            self._reset_game()
    
    def _update_display(self, show_all: bool = False):

        for widget in self.dealer_cards_frame.winfo_children():
            widget.destroy()
        for widget in self.player_cards_frame.winfo_children():
            widget.destroy()
        
        dealer_cards = self._dealer.hand.cards
        for i, card in enumerate(dealer_cards):
            if i == 1 and not show_all and not self._waiting_for_bet:
                label = tk.Label(
                    self.dealer_cards_frame,
                    text="???",
                    font=('Arial', 20),
                    bg='white',
                    fg='black',
                    width=4,
                    height=2,
                    relief=tk.RAISED
                )
            else:
                label = tk.Label(
                    self.dealer_cards_frame,
                    text=str(card),
                    font=('Arial', 20),
                    bg='white',
                    fg='black',
                    width=4,
                    height=2,
                    relief=tk.RAISED
                )
            label.pack(side=tk.LEFT, padx=5)
        
        for card in self._player.hand.cards:
            label = tk.Label(
                self.player_cards_frame,
                text=str(card),
                font=('Arial', 20),
                bg='white',
                fg='black',
                width=4,
                height=2,
                relief=tk.RAISED
            )
            label.pack(side=tk.LEFT, padx=5)
        
        dealer_value = self._dealer.hand.get_value() if show_all or self._waiting_for_bet else "?"
        self.dealer_label.config(text=f"ДИЛЕР = {dealer_value}")
        self.player_label.config(text=f"ГРАВЕЦЬ = {self._player.hand.get_value()}")
    
    def _update_balance_display(self):
        self.balance_label.config(text=f"Баланс: ${self._player.balance}")
    
    def _update_stats(self):
        stats = self._player.stats.to_dict()
        self.stats_label.config(
            text=f"Статистика: Виграшів: {stats['hands_won']} | "
                 f"Програшів: {stats['hands_lost']} | "
                 f"Нічиїх: {stats['hands_pushed']} | "
                 f"Blackjack: {stats['blackjacks']}"
        )
    
    def _reset_game(self):

        self._player = HumanPlayer(self._player.name)
        self._engine = GameEngine(self._player, self._dealer)
        self._engine.start_game()
        self._waiting_for_bet = True
        self._update_balance_display()
        self.message_label.config(text="Нова гра! Зробіть ставку.")
    
    def run(self):

        name = tk.simpledialog.askstring("Ім'я", "Введіть ваше ім'я:", parent=self.root)
        if not name:
            name = "Гравець"
        
        self._player = HumanPlayer(name)
        self._dealer = Dealer()
        self._engine = GameEngine(self._player, self._dealer)
        self._engine.start_game()
        
        self._update_balance_display()
        self.message_label.config(text="Зробіть ставку!")
        
        self.root.mainloop()