"""
Консольний інтерфейс користувача
"""

import os
from typing import Optional, List
from models.player import HumanPlayer, Dealer
from game.engine import GameEngine
from game.betting import (
    BettingStrategy, FlatBettingStrategy, MartingaleStrategy,
    FibonacciStrategy, DAlenbertStrategy, PercentageStrategy
)
from constants import GameConstants, GameAction, MESSAGES


class ConsoleUI:
    """Консольний інтерфейс користувача"""
    
    def __init__(self):
        self._player: Optional[HumanPlayer] = None
        self._dealer: Optional[Dealer] = None
        self._engine: Optional[GameEngine] = None
        self._betting_strategy: Optional[BettingStrategy] = None
        self._last_results: List[str] = []
        self._rounds_played = 0
    
    def clear_screen(self) -> None:
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self) -> None:
        print("\n" + "=" * 60)
        print(" ♠ ♥ ♣ ♦  " + MESSAGES["welcome"] + "  ♠ ♥ ♣ ♦")
        print("=" * 60)
        print(f" Мінімальна ставка: ${GameConstants.MIN_BET}")
        print(f" Максимальна ставка: ${GameConstants.MAX_BET}")
        print(f" Виплата за Blackjack: {GameConstants.BLACKJACK_PAYOUT}:1")
        print("=" * 60)
    
    def print_hand(self, name: str, hand, hide_first: bool = False) -> None:
        cards = hand.cards
        if not cards:
            print(f"{name}: []")
            return
        
        if hide_first and len(cards) > 0:
            cards_str = f"{cards[0]}, [HIDDEN]"
            value_str = "?"
        else:
            cards_str = ", ".join(str(c) for c in cards)
            value_str = str(hand.get_value())
        
        print(f"{name}: {cards_str} = {value_str}")
    
    def print_game_state(self, hide_dealer_card: bool = True) -> None:
        print("\n" + "-" * 40)
        self.print_hand(f"🎮 {self._player.name}", self._player.hand)
        self.print_hand("🤖 Дилер", self._dealer.hand, hide_dealer_card)
        print(f"💰 Баланс: ${self._player.balance}")
        print("-" * 40)
    
    def print_statistics(self) -> None:
        stats = self._player.stats.to_dict()
        print("\n📊 СТАТИСТИКА:")
        print(f"   Зіграно рук: {stats['hands_played']}")
        print(f"   Виграшів: {stats['hands_won']}")
        print(f"   Програшів: {stats['hands_lost']}")
        print(f"   Нічиїх: {stats['hands_pushed']}")
        print(f"   Blackjack: {stats['blackjacks']}")
        print(f"   Чистий прибуток: ${stats['net_profit']}")
        print(f"   Відсоток виграшів: {stats['win_rate']}%")
    
    def select_betting_strategy(self) -> Optional[BettingStrategy]:
        print("\n🎲 ВИБІР СТРАТЕГІЇ СТАВОК:")
        print("   1. Flat Betting - фіксована ставка")
        print("   2. Martingale - подвоєння після програшу")
        print("   3. Fibonacci - послідовність Фібоначчі")
        print("   4. D'Alembert - збільшення/зменшення на 1")
        print("   5. Percentage - відсоток від балансу")
        print("   6. Без стратегії (ручне керування)")
        
        while True:
            choice = input("\n👉 Ваш вибір (1-6): ").strip()
            
            if choice == "1":
                return FlatBettingStrategy()
            elif choice == "2":
                return MartingaleStrategy()
            elif choice == "3":
                return FibonacciStrategy()
            elif choice == "4":
                return DAlenbertStrategy()
            elif choice == "5":
                try:
                    percent = float(input("   Відсоток від балансу (1-50): "))
                    percent = max(1, min(50, percent))
                    return PercentageStrategy(percent)
                except ValueError:
                    return PercentageStrategy(5)
            elif choice == "6":
                return None
            else:
                print("   ❌ Неправильний вибір. Спробуйте ще раз.")
    
    def get_bet_from_player(self) -> int:
        """Отримання ставки від гравця"""
        if self._betting_strategy:
            bet = self._betting_strategy.calculate_bet(self._player.balance, self._last_results)
            print(f"\n💵 Стратегія рекомендує ставку: ${bet}")
            
            while True:
                choice = input("   Використати цю ставку? (y/n): ").lower()
                if choice == 'y':
                    return bet
                elif choice == 'n':
                    break
                else:
                    print("   Введіть y або n")
        
        while True:
            try:
                bet_str = input(f"\n Ваша ставка (${GameConstants.MIN_BET}-${GameConstants.MAX_BET}): ")
                bet = int(bet_str)
                
                if bet < GameConstants.MIN_BET:
                    print(f"    Мінімальна ставка: ${GameConstants.MIN_BET}")
                    continue
                if bet > GameConstants.MAX_BET:
                    print(f"    Максимальна ставка: ${GameConstants.MAX_BET}")
                    continue
                if bet > self._player.balance:
                    print(f"    Недостатньо коштів! Баланс: ${self._player.balance}")
                    continue
                
                return bet
            except ValueError:
                print("    Будь ласка, введіть число!")
    
    def get_player_action(self) -> GameAction:
        hand = self._player.hand
        can_double = hand.can_double()
        can_split = hand.can_split()
        can_surrender = hand.can_surrender()
        
        print("\n ДОСТУПНІ ДІЇ:")
        print("   1. Hit (взяти карту)")
        print("   2. Stand (зупинитися)")
        
        if can_double:
            print("   3. Double (подвоїти ставку)")
        if can_split:
            print("   4. Split (розділити карти)")
        if can_surrender:
            print("   5. Surrender (здатися)")
        
        while True:
            choice = input("\n Ваш вибір: ").strip()
            
            if choice == "1":
                return GameAction.HIT
            elif choice == "2":
                return GameAction.STAND
            elif choice == "3" and can_double:
                return GameAction.DOUBLE
            elif choice == "4" and can_split:
                return GameAction.SPLIT
            elif choice == "5" and can_surrender:
                return GameAction.SURRENDER
            else:
                print("    Неправильний вибір!")
    
    def show_round_result(self, result: str, message: str, profit: int = 0) -> None:
        print("\n" + "=" * 40)
        
        if result == "win":
            print(f"    {message}")
        elif result == "loss":
            print(f"    {message}")
        elif result == "blackjack":
            print(f"    {message}")
        elif result == "push":
            print(f"    {message}")
        else:
            print(f"    {message}")
        
        print("=" * 40)
        
        print("\n📋 ФІНАЛЬНІ КАРТИ:")
        self.print_hand(f"🎮 {self._player.name}", self._player.hand, False)
        self.print_hand("🤖 Дилер", self._dealer.hand, False)
        print(f"💰 Баланс: ${self._player.balance}")
    
    def play_round(self) -> bool:
        """Один раунд гри"""
        if self._player.balance < GameConstants.MIN_BET:
            print(f"\n Недостатньо коштів для мінімальної ставки!")
            return False
        
        # Скидаємо стан перед новим раундом
        self._engine.reset_for_new_round()
        
        # Ставка
        bet = self.get_bet_from_player()
        
        if not self._engine.place_bet(bet):
            print(f"    {self._engine.state.message}")
            return False
        
        # Роздача карт
        self._engine.deal_initial_cards()
        self.print_game_state(hide_dealer_card=True)
        
        # Перевірка Blackjack
        blackjack_result = self._engine.check_blackjack()
        if blackjack_result:
            self.show_round_result(blackjack_result, self._engine.state.message)
            self._last_results.append(blackjack_result)
            self._rounds_played += 1
            return True
        
        # Хід гравця
        player_turn_active = True
        while player_turn_active and not self._player.hand.is_busted():
            action = self.get_player_action()
            
            if action == GameAction.SPLIT:
                print("    Функція Split в розробці")
                continue
            
            is_active, message = self._engine.play_action(action)
            print(f"\n    {message}")
            self.print_game_state(hide_dealer_card=True)
            
            if not is_active:
                player_turn_active = False
        
        # Хід дилера
        if not self._player.hand.is_busted() and self._engine.current_bet > 0:
            self._engine.dealer_turn()
            print(f"\n    {self._engine.state.message}")
            self.print_game_state(hide_dealer_card=False)
        
        # Визначення переможця
        if self._engine.current_bet > 0:
            result = self._engine.determine_winner()
            self.show_round_result(result, self._engine.state.message)
            self._last_results.append(result)
        else:
            self._last_results.append("loss")
        
        self._rounds_played += 1
        
        if self._betting_strategy:
            self._betting_strategy.reset()
        
        return True
    
    def run(self) -> None:
        """Головний цикл гри"""
        self.clear_screen()
        self.print_header()
        
        name = input("\n Введіть ваше ім'я: ").strip()
        if not name:
            name = "Гравець"
        
        self._betting_strategy = self.select_betting_strategy()
        if self._betting_strategy:
            print(f"\n Обрано стратегію: {self._betting_strategy.name}")
        
        self._player = HumanPlayer(name)
        self._dealer = Dealer()
        self._engine = GameEngine(self._player, self._dealer)
        self._engine.start_game()
        
        print(f"\n🎮 Починаємо гру! Початковий баланс: ${self._player.balance}")
        input("\nНатисніть Enter для початку...")
        
        game_active = True
        while game_active and self._player.balance >= GameConstants.MIN_BET:
            self.clear_screen()
            self.print_header()
            self.print_statistics()
            
            print(f"\n РАУНД #{self._rounds_played + 1}")
            
            try:
                if not self.play_round():
                    if self._player.balance < GameConstants.MIN_BET:
                        print(f"\n Недостатньо коштів для продовження!")
                        break
                    continue
                
                print("\n" + "-" * 40)
                choice = input(" Зіграємо ще? (y/n): ").lower()
                if choice != 'y':
                    game_active = False
                    break
                    
            except KeyboardInterrupt:
                print("\n\n Гру перервано.")
                break
            except Exception as e:
                print(f"\n Помилка: {e}")
                break
        
        self.clear_screen()
        self.print_header()
        
        print("\n" + "=" * 50)
        print(" ПІДСУМКИ ГРИ ")
        print("=" * 50)
        
        print(f"\n Гравець: {self._player.name}")
        print(f" Зіграно раундів: {self._rounds_played}")
        print(f" Фінальний баланс: ${self._player.balance}")
        
        self.print_statistics()
        
        if self._player.balance > GameConstants.INITIAL_BALANCE:
            profit = self._player.balance - GameConstants.INITIAL_BALANCE
            print(f"\n ВІТАЄМО! Ви заробили ${profit}!")
        elif self._player.balance < GameConstants.INITIAL_BALANCE:
            loss = GameConstants.INITIAL_BALANCE - self._player.balance
            print(f"\n Ви програли ${loss}. Наступного разу пощастить!")
        else:
            print("\n Ви залишилися при своїх.")
        
        print("\n" + "=" * 50)
        print("Дякуємо за гру! ♠ ♥ ♣ ♦")
        print("=" * 50)


def main():
    ui = ConsoleUI()
    ui.run()


if __name__ == "__main__":
    main()