"""
Ігровий двигун - основна логіка гри
"""

from typing import List, Optional, Tuple
from models.player import HumanPlayer, Dealer
from models.deck import ShoeManager
from models.game_state import GameState, GamePhase
from constants import GameConstants, GameAction
from exceptions import InsufficientFundsError, InvalidBetError


class GameEngine:
    """Головний двигун гри"""
    
    def __init__(self, player: HumanPlayer, dealer: Dealer):
        self._player = player
        self._dealer = dealer
        self._shoe_manager = ShoeManager()
        self._state = GameState()
        self._current_bet = 0
    
    @property
    def state(self) -> GameState:
        return self._state
    
    @property
    def current_bet(self) -> int:
        return self._current_bet
    
    def start_game(self) -> None:
        """Початок гри"""
        self._shoe_manager.initialize(GameConstants.DECK_COUNT)
        self._state.phase = GamePhase.BETTING
        self._state.round_number = 1
    
    def reset_for_new_round(self) -> None:
        """Скидання для нового раунду"""
        self._player.clear_hands()
        self._dealer.clear_hands()
        self._current_bet = 0
        self._state.phase = GamePhase.BETTING
        self._state.message = ""
        self._state.last_action = None
    
    def place_bet(self, amount: int) -> bool:
        """Розміщення ставки"""
        try:
            self._player.place_bet(amount)
            self._current_bet = amount
            self._state.round_bets[self._player.name] = amount
            return True
        except (InsufficientFundsError, InvalidBetError) as e:
            self._state.message = str(e)
            return False
    
    def deal_initial_cards(self) -> None:
        """Початкова роздача карт"""
        self._state.phase = GamePhase.DEALING
        
        self._player.clear_hands()
        self._dealer.clear_hands()
        
        shoe = self._shoe_manager.shoe
        
        self._player.hand.add_card(shoe.draw())
        self._player.hand.add_card(shoe.draw())
        self._dealer.hand.add_card(shoe.draw())
        self._dealer.hand.add_card(shoe.draw())
        
        self._state.phase = GamePhase.PLAYER_TURN
    
    def check_blackjack(self) -> Optional[str]:
        """Перевірка на натуральний Blackjack"""
        player_blackjack = self._player.hand.is_blackjack()
        dealer_blackjack = self._dealer.hand.is_blackjack()
        
        if player_blackjack and dealer_blackjack:
            self._player.push_bet()
            self._state.message = "Обидва мають Blackjack! Нічия!"
            self._current_bet = 0
            return "push"
        elif player_blackjack:
            # Blackjack: виплата 3:2 (ставка + 1.5 * ставка)
            winnings = int(self._current_bet * (1 + GameConstants.BLACKJACK_PAYOUT))
            self._player.add_money(winnings)
            self._player._current_bet = 0
            self._state.message = f"BLACKJACK! Ви виграли ${int(self._current_bet * GameConstants.BLACKJACK_PAYOUT)}!"
            self._current_bet = 0
            return "blackjack"
        elif dealer_blackjack:
            self._player.lose_bet()
            self._state.message = "У дилера Blackjack! Ви програли."
            self._current_bet = 0
            return "loss"
        
        return None
    
    def player_hit(self) -> Tuple[bool, str]:
        """Гравець бере карту"""
        shoe = self._shoe_manager.shoe
        card = shoe.draw()
        self._player.hand.add_card(card)
        
        if self._player.hand.is_busted():
            self._player.lose_bet()
            self._state.message = f"Перебір! {self._player.hand} = {self._player.hand.get_value()}"
            self._current_bet = 0
            return False, self._state.message
        
        return True, f"Отримано карту: {card}"
    
    def player_stand(self) -> None:
        """Гравець зупиняється"""
        self._state.message = "Ви зупинилися"
    
    def player_double(self) -> Tuple[bool, str]:
        """Подвоєння ставки"""
        try:
            self._player.double_bet()
            self._current_bet *= 2
            shoe = self._shoe_manager.shoe
            card = shoe.draw()
            self._player.hand.add_card(card)
            
            if self._player.hand.is_busted():
                self._player.lose_bet()
                self._current_bet = 0
                return False, f"Перебір після подвоєння! {self._player.hand.get_value()}"
            
            return True, f"Подвоєння! Отримано: {card}"
        except InsufficientFundsError as e:
            return False, str(e)
    
    def player_surrender(self) -> None:
        """Здача гри (повертає половину ставки)"""
        refund = self._current_bet // 2
        self._player.add_money(refund)
        self._player.lose_bet()
        self._state.message = f"Ви здалися. Повернуто: ${refund}"
        self._current_bet = 0
    
    def dealer_turn(self) -> None:
        """Хід дилера"""
        self._state.phase = GamePhase.DEALER_TURN
        shoe = self._shoe_manager.shoe
        
        while self._dealer.want_action(self._dealer.hand, None) == GameAction.HIT:
            card = shoe.draw()
            self._dealer.hand.add_card(card)
            self._state.message = f"Дилер бере: {card}"
        
        if self._dealer.hand.is_busted():
            self._state.message = "Дилер перебрав!"
    
    def determine_winner(self) -> str:
        """Визначення переможця з правильною виплатою"""
        player_value = self._player.hand.get_value()
        dealer_value = self._dealer.hand.get_value()
        
        # Перевірка чи гравець не перебрав
        if player_value > 21:
            self._player.lose_bet()
            self._state.message = f"Перебір! ({player_value}) Ви програли ${self._current_bet}"
            self._current_bet = 0
            return "loss"
        
        # Перевірка чи дилер перебрав
        if dealer_value > 21:
            # Гравець виграє 1:1 (отримує назад ставку + виграш)
            total_winnings = self._current_bet * 2
            self._player.add_money(total_winnings)
            self._state.message = f"Дилер перебрав! ({dealer_value}) Ви виграли ${self._current_bet}!"
            self._current_bet = 0
            return "win"
        
        # Порівняння очок
        if player_value > dealer_value:
            total_winnings = self._current_bet * 2
            self._player.add_money(total_winnings)
            self._state.message = f"Ви виграли! {player_value} vs {dealer_value} (+${self._current_bet})"
            self._current_bet = 0
            return "win"
        elif dealer_value > player_value:
            self._player.lose_bet()
            self._state.message = f"Дилер виграв! {dealer_value} vs {player_value} (втрачено ${self._current_bet})"
            self._current_bet = 0
            return "loss"
        else:
            self._player.push_bet()
            self._state.message = f"Нічия! {player_value} vs {dealer_value}"
            self._current_bet = 0
            return "push"
    
    def play_action(self, action: GameAction) -> Tuple[bool, str]:
        """Виконання дії гравця"""
        if action == GameAction.HIT:
            return self.player_hit()
        elif action == GameAction.STAND:
            self.player_stand()
            return False, "stand"
        elif action == GameAction.DOUBLE:
            return self.player_double()
        elif action == GameAction.SURRENDER:
            self.player_surrender()
            return False, "surrender"
        
        return False, "Невідома дія"
    
    def is_game_over(self) -> bool:
        """Перевірка завершення гри"""
        return self._player.balance < GameConstants.MIN_BET
    
    def get_game_summary(self) -> dict:
        """Отримання підсумку гри"""
        return {
            "player_name": self._player.name,
            "final_balance": self._player.balance,
            "rounds_played": self._state.round_number - 1,
            "player_stats": self._player.stats.to_dict()
        }