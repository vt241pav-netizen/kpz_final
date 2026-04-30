from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from dataclasses import dataclass
from models.hand import Hand
from models.card import Card 
from constants import GameConstants, GameAction, DifficultyLevel
from exceptions import InsufficientFundsError, InvalidBetError


class PlayerObserver(ABC):
    
    @abstractmethod
    def on_balance_changed(self, player: 'Player', old_balance: int, new_balance: int) -> None:
        pass
    
    @abstractmethod
    def on_bet_placed(self, player: 'Player', bet: int) -> None:
        pass
    
    @abstractmethod
    def on_hand_completed(self, player: 'Player', hand: Hand, result: str) -> None:
        pass


@dataclass
class PlayerStats:
    hands_played: int = 0
    hands_won: int = 0
    hands_lost: int = 0
    hands_pushed: int = 0
    blackjacks: int = 0
    total_bet: int = 0
    total_won: int = 0
    max_win: int = 0
    max_loss: int = 0
    
    @property
    def win_rate(self) -> float:
        if self.hands_played == 0:
            return 0
        return (self.hands_won / self.hands_played) * 100
    
    @property
    def net_profit(self) -> int:
        return self.total_won - self.total_bet
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "hands_played": self.hands_played,
            "hands_won": self.hands_won,
            "hands_lost": self.hands_lost,
            "hands_pushed": self.hands_pushed,
            "blackjacks": self.blackjacks,
            "total_bet": self.total_bet,
            "total_won": self.total_won,
            "net_profit": self.net_profit,
            "win_rate": round(self.win_rate, 2)
        }


class Player(ABC):
    
    def __init__(self, name: str):
        self._name = name
        self._hands: List[Hand] = [Hand()]
        self._current_hand_index = 0
        self._observers: List[PlayerObserver] = []
        self._stats = PlayerStats()
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def hand(self) -> Hand:
        return self._hands[self._current_hand_index]
    
    @property
    def hands(self) -> List[Hand]:
        return self._hands.copy()
    
    @property
    def stats(self) -> PlayerStats:
        return self._stats
    
    def attach(self, observer: PlayerObserver) -> None:
        self._observers.append(observer)
    
    def detach(self, observer: PlayerObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)
    
    def _notify_balance_change(self, old: int, new: int) -> None:
        for observer in self._observers:
            observer.on_balance_changed(self, old, new)
    
    def _notify_bet_placed(self, bet: int) -> None:
        for observer in self._observers:
            observer.on_bet_placed(self, bet)
    
    def _notify_hand_completed(self, hand: Hand, result: str) -> None:
        for observer in self._observers:
            observer.on_hand_completed(self, hand, result)
        self._update_stats(result)
    
    def _update_stats(self, result: str) -> None:
        self._stats.hands_played += 1
        if result == "win":
            self._stats.hands_won += 1
        elif result == "loss":
            self._stats.hands_lost += 1
        elif result == "push":
            self._stats.hands_pushed += 1
        elif result == "blackjack":
            self._stats.blackjacks += 1
            self._stats.hands_won += 1
    
    def clear_hands(self) -> None:
        self._hands = [Hand()]
        self._current_hand_index = 0
    
    def add_hand_for_split(self) -> None:
        new_hand = Hand()
        if len(self.hand.cards) >= 2:
            second_card = self.hand.remove_card(1)
            new_hand.add_card(second_card)
        self._hands.append(new_hand)
    
    def next_hand(self) -> bool:
        if self._current_hand_index + 1 < len(self._hands):
            self._current_hand_index += 1
            return True
        return False
    
    def reset_hand_pointer(self) -> None:
        self._current_hand_index = 0
    
    @abstractmethod
    def make_bet(self) -> int:
        pass
    
    @abstractmethod
    def want_action(self, hand: Hand, dealer_upcard: 'Card') -> GameAction:  
        pass
    
    @abstractmethod
    def want_insurance(self, dealer_upcard: 'Card') -> bool: 
        pass


class HumanPlayer(Player):
    
    def __init__(self, name: str, balance: int = GameConstants.INITIAL_BALANCE):
        super().__init__(name)
        self._balance = balance
        self._current_bet = 0
    
    @property
    def balance(self) -> int:
        return self._balance
    
    @property
    def current_bet(self) -> int:
        return self._current_bet
    
    def make_bet(self) -> int:
        return GameConstants.MIN_BET
    
    def place_bet(self, amount: int) -> None:
        if amount < GameConstants.MIN_BET:
            raise InvalidBetError(amount, GameConstants.MIN_BET, GameConstants.MAX_BET)
        if amount > GameConstants.MAX_BET:
            raise InvalidBetError(amount, GameConstants.MIN_BET, GameConstants.MAX_BET)
        if amount > self._balance:
            raise InsufficientFundsError(self._balance, amount)
        
        old = self._balance
        self._balance -= amount
        self._current_bet = amount
        self._notify_balance_change(old, self._balance)
        self._notify_bet_placed(amount)
    
    def add_money(self, amount: int) -> None:
        if amount <= 0:
            return
        old = self._balance
        self._balance += amount
        self._notify_balance_change(old, self._balance)
    
    def subtract_money(self, amount: int) -> None:
        if amount <= 0:
            return
        if amount > self._balance:
            raise InsufficientFundsError(self._balance, amount)
        old = self._balance
        self._balance -= amount
        self._notify_balance_change(old, self._balance)
    
    def win_bet(self, multiplier: float = 1.0) -> None:

        winnings = int(self._current_bet * (1 + multiplier))
        self.add_money(winnings)
        self._notify_hand_completed(self.hand, "blackjack" if multiplier == GameConstants.BLACKJACK_PAYOUT else "win")
        self._current_bet = 0
    
    def lose_bet(self) -> None:
        self._notify_hand_completed(self.hand, "loss")
        self._current_bet = 0
    
    def push_bet(self) -> None:
        self.add_money(self._current_bet)
        self._notify_hand_completed(self.hand, "push")
        self._current_bet = 0
    
    def double_bet(self) -> None:
        if self._current_bet * 2 > self._balance:
            raise InsufficientFundsError(self._balance, self._current_bet * 2)
        
        old = self._balance
        self._balance -= self._current_bet
        self._current_bet *= 2
        self._notify_balance_change(old, self._balance)
    
    def want_action(self, hand: Hand, dealer_upcard: Card) -> GameAction:
        return GameAction.STAND
    
    def want_insurance(self, dealer_upcard: Card) -> bool:
        return False


class Dealer(Player):
    
    def __init__(self):
        super().__init__("Дилер")
    
    def make_bet(self) -> int:
        return 0
    
    def want_action(self, hand: Hand, dealer_upcard: Card) -> GameAction:
        if hand.get_value() < GameConstants.DEALER_STAND_THRESHOLD:
            return GameAction.HIT
        return GameAction.STAND
    
    def want_insurance(self, dealer_upcard: Card) -> bool:
        return False
    
    def show_initial_cards(self) -> str:
        cards = self.hand.cards
        if not cards:
            return ""
        if len(cards) == 1:
            return str(cards[0])
        return f"{cards[0]}, [HIDDEN]"
    
    def reveal_hidden_card(self) -> str:
        cards = self.hand.cards
        if len(cards) >= 2:
            return str(cards[1])
        return ""


class AIPlayer(Player):
    
    def __init__(self, name: str, balance: int, difficulty: DifficultyLevel = DifficultyLevel.NORMAL):
        super().__init__(name)
        self._balance = balance
        self._difficulty = difficulty
        self._current_bet = 0
    
    @property
    def balance(self) -> int:
        return self._balance
    
    def make_bet(self) -> int:
        if self._difficulty == DifficultyLevel.EASY:
            bet = GameConstants.MIN_BET
        elif self._difficulty == DifficultyLevel.NORMAL:
            bet = min(GameConstants.MIN_BET * 2, self._balance // 10)
        elif self._difficulty == DifficultyLevel.HARD:
            bet = min(GameConstants.MIN_BET * 5, self._balance // 5)
        else:
            bet = min(GameConstants.MAX_BET // 2, self._balance // 3)
        
        return max(GameConstants.MIN_BET, min(bet, GameConstants.MAX_BET, self._balance))
    
    def want_action(self, hand: Hand, dealer_upcard: Card) -> GameAction:
        player_value = hand.get_value()
        dealer_value = dealer_upcard.value
        
        import random
        if self._difficulty == DifficultyLevel.EASY and random.random() < 0.3:
            return random.choice([GameAction.HIT, GameAction.STAND])
        
        if player_value >= 17:
            return GameAction.STAND
        elif player_value <= 11:
            return GameAction.HIT
        elif player_value >= 12 and player_value <= 16:
            if dealer_value >= 7:
                return GameAction.HIT
            else:
                return GameAction.STAND
        
        return GameAction.STAND
    
    def want_insurance(self, dealer_upcard: Card) -> bool:
        return False
    
    def add_money(self, amount: int) -> None:
        self._balance += amount
    
    def subtract_money(self, amount: int) -> None:
        self._balance -= amount