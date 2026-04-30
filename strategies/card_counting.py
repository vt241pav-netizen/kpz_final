
from typing import List
from constants import GameConstants, CardConstants 


class CardCountingStrategy:
    
    def __init__(self):
        self._running_count = 0
        self._true_count = 0
        self._decks_remaining = GameConstants.DECK_COUNT  
    
    def update_count(self, card) -> None:
        self._running_count += card.count_value
    
    def update_decks_remaining(self, decks: float) -> None:
        self._decks_remaining = decks
        self._update_true_count()
    
    def _update_true_count(self) -> None:
        if self._decks_remaining > 0:
            self._true_count = self._running_count / self._decks_remaining
        else:
            self._true_count = self._running_count
    
    @property
    def true_count(self) -> float:
        return self._true_count
    
    @property
    def running_count(self) -> int:
        return self._running_count
    
    def should_increase_bet(self) -> bool:
        return self._true_count >= 2
    
    def get_bet_multiplier(self) -> float:
        if self._true_count <= 0:
            return 1.0
        elif self._true_count <= 1:
            return 1.5
        elif self._true_count <= 2:
            return 2.0
        elif self._true_count <= 3:
            return 3.0
        else:
            return 4.0
    
    def take_insurance(self) -> bool:
        return self._true_count >= 3
    
    def reset(self) -> None:
        self._running_count = 0
        self._true_count = 0


class HiLoCounter(CardCountingStrategy):
    
    def __init__(self, deck_count: int = 6):
        super().__init__()
        self._deck_count = deck_count
        self._decks_remaining = deck_count
        self._history: List[int] = []
    
    def update(self, card) -> None:
        self._running_count += card.count_value
        self._history.append(self._running_count)
    
    def update_decks_remaining(self, decks: float) -> None:
        self._decks_remaining = decks
        self._update_true_count()
    
    @property
    def true_count(self) -> float:
        if self._decks_remaining > 0:
            return self._running_count / self._decks_remaining
        return self._running_count
    
    def get_bet_multiplier(self) -> float:
        tc = self.true_count
        if tc <= 0:
            return 0.5
        elif tc == 1:
            return 1.0
        elif tc == 2:
            return 2.0
        elif tc == 3:
            return 4.0
        else:
            return 6.0
    
    def should_take_insurance(self) -> bool:
        return self.true_count >= 3
    
    def reset(self) -> None:
        self._running_count = 0
        self._history.clear()


class OmegaIICounter:
    
    _VALUES = {
        "2": 1, "3": 1, "4": 2, "5": 2, "6": 2,
        "7": 1, "8": 0, "9": -1, "10": -2,
        "J": -2, "Q": -2, "K": -2, "A": 0
    }
    
    def __init__(self, deck_count: int = 6):
        self._running_count = 0
        self._deck_count = deck_count
        self._decks_remaining = deck_count
    
    def update(self, card) -> None:
        self._running_count += self._VALUES.get(card.rank, 0)
    
    def update_decks_remaining(self, decks: float) -> None:
        self._decks_remaining = decks
    
    @property
    def true_count(self) -> float:
        if self._decks_remaining > 0:
            return self._running_count / self._decks_remaining
        return self._running_count
    
    def reset(self) -> None:
        self._running_count = 0