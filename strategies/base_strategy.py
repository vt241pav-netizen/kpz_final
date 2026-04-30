from models.card import Card
from typing import Dict, Tuple, Optional
from constants import GameAction, CardConstants
from constants import GameAction, GameConstants

class BasicStrategy:

    
    HARD_TABLE: Dict[Tuple[int, int], GameAction] = {
        (5, 2): GameAction.HIT, (5, 3): GameAction.HIT, (5, 4): GameAction.HIT,
        (6, 2): GameAction.HIT, (6, 3): GameAction.HIT, (6, 4): GameAction.HIT,
        (7, 2): GameAction.HIT, (7, 3): GameAction.HIT, (7, 4): GameAction.HIT,
        (8, 2): GameAction.HIT, (8, 3): GameAction.HIT, (8, 4): GameAction.HIT,
        (9, 2): GameAction.HIT, (9, 3): GameAction.DOUBLE, (9, 4): GameAction.DOUBLE,
        (9, 5): GameAction.DOUBLE, (9, 6): GameAction.DOUBLE, (9, 7): GameAction.HIT,
        (10, 2): GameAction.DOUBLE, (10, 3): GameAction.DOUBLE, (10, 4): GameAction.DOUBLE,
        (10, 5): GameAction.DOUBLE, (10, 6): GameAction.DOUBLE, (10, 7): GameAction.DOUBLE,
        (10, 8): GameAction.DOUBLE, (10, 9): GameAction.DOUBLE, (10, 10): GameAction.HIT,
        (11, 2): GameAction.DOUBLE, (11, 3): GameAction.DOUBLE, (11, 4): GameAction.DOUBLE,
        (11, 5): GameAction.DOUBLE, (11, 6): GameAction.DOUBLE, (11, 7): GameAction.DOUBLE,
        (11, 8): GameAction.DOUBLE, (11, 9): GameAction.DOUBLE, (11, 10): GameAction.DOUBLE,
        (12, 2): GameAction.HIT, (12, 3): GameAction.HIT, (12, 4): GameAction.STAND,
        (12, 5): GameAction.STAND, (12, 6): GameAction.STAND, (12, 7): GameAction.HIT,
        (12, 8): GameAction.HIT, (12, 9): GameAction.HIT, (12, 10): GameAction.HIT,
        (13, 2): GameAction.STAND, (13, 3): GameAction.STAND, (13, 4): GameAction.STAND,
        (13, 5): GameAction.STAND, (13, 6): GameAction.STAND, (13, 7): GameAction.HIT,
        (13, 8): GameAction.HIT, (13, 9): GameAction.HIT, (13, 10): GameAction.HIT,
        (14, 2): GameAction.STAND, (14, 3): GameAction.STAND, (14, 4): GameAction.STAND,
        (14, 5): GameAction.STAND, (14, 6): GameAction.STAND, (14, 7): GameAction.HIT,
        (14, 8): GameAction.HIT, (14, 9): GameAction.HIT, (14, 10): GameAction.HIT,
        (15, 2): GameAction.STAND, (15, 3): GameAction.STAND, (15, 4): GameAction.STAND,
        (15, 5): GameAction.STAND, (15, 6): GameAction.STAND, (15, 7): GameAction.HIT,
        (15, 8): GameAction.HIT, (15, 9): GameAction.HIT, (15, 10): GameAction.HIT,
        (16, 2): GameAction.STAND, (16, 3): GameAction.STAND, (16, 4): GameAction.STAND,
        (16, 5): GameAction.STAND, (16, 6): GameAction.STAND, (16, 7): GameAction.HIT,
        (16, 8): GameAction.HIT, (16, 9): GameAction.HIT, (16, 10): GameAction.HIT,
        (17, 2): GameAction.STAND, (17, 3): GameAction.STAND, (17, 4): GameAction.STAND,
        (17, 5): GameAction.STAND, (17, 6): GameAction.STAND, (17, 7): GameAction.STAND,
        (17, 8): GameAction.STAND, (17, 9): GameAction.STAND, (17, 10): GameAction.STAND,
    }
    
    SOFT_TABLE: Dict[Tuple[int, int], GameAction] = {
        (13, 2): GameAction.HIT, (13, 3): GameAction.HIT, (13, 4): GameAction.HIT,
        (13, 5): GameAction.HIT, (13, 6): GameAction.HIT, (13, 7): GameAction.HIT,
        (14, 2): GameAction.HIT, (14, 3): GameAction.HIT, (14, 4): GameAction.HIT,
        (14, 5): GameAction.HIT, (14, 6): GameAction.HIT, (14, 7): GameAction.HIT,
        (15, 2): GameAction.HIT, (15, 3): GameAction.HIT, (15, 4): GameAction.HIT,
        (15, 5): GameAction.HIT, (15, 6): GameAction.HIT, (15, 7): GameAction.HIT,
        (16, 2): GameAction.HIT, (16, 3): GameAction.HIT, (16, 4): GameAction.HIT,
        (16, 5): GameAction.HIT, (16, 6): GameAction.HIT, (16, 7): GameAction.HIT,
        (17, 2): GameAction.HIT, (17, 3): GameAction.DOUBLE, (17, 4): GameAction.DOUBLE,
        (17, 5): GameAction.DOUBLE, (17, 6): GameAction.DOUBLE, (17, 7): GameAction.HIT,
        (18, 2): GameAction.STAND, (18, 3): GameAction.STAND, (18, 4): GameAction.STAND,
        (18, 5): GameAction.STAND, (18, 6): GameAction.STAND, (18, 7): GameAction.HIT,
        (19, 2): GameAction.STAND, (19, 3): GameAction.STAND, (19, 4): GameAction.STAND,
        (19, 5): GameAction.STAND, (19, 6): GameAction.STAND, (19, 7): GameAction.STAND,
        (20, 2): GameAction.STAND, (20, 3): GameAction.STAND, (20, 4): GameAction.STAND,
        (20, 5): GameAction.STAND, (20, 6): GameAction.STAND, (20, 7): GameAction.STAND,
        (21, 2): GameAction.STAND, (21, 3): GameAction.STAND, (21, 4): GameAction.STAND,
    }
    
    PAIR_TABLE: Dict[Tuple[str, int], Optional[GameAction]] = {
        ("A", 2): GameAction.SPLIT, ("A", 3): GameAction.SPLIT, ("A", 4): GameAction.SPLIT,
        ("A", 5): GameAction.SPLIT, ("A", 6): GameAction.SPLIT, ("A", 7): GameAction.SPLIT,
        ("A", 8): GameAction.SPLIT, ("A", 9): GameAction.SPLIT, ("A", 10): GameAction.SPLIT,
        ("8", 2): GameAction.SPLIT, ("8", 3): GameAction.SPLIT, ("8", 4): GameAction.SPLIT,
        ("8", 5): GameAction.SPLIT, ("8", 6): GameAction.SPLIT, ("8", 7): GameAction.SPLIT,
        ("8", 8): GameAction.SPLIT, ("8", 9): GameAction.SPLIT, ("8", 10): GameAction.HIT,
        ("9", 2): GameAction.SPLIT, ("9", 3): GameAction.SPLIT, ("9", 4): GameAction.SPLIT,
        ("9", 5): GameAction.SPLIT, ("9", 6): GameAction.SPLIT, ("9", 7): GameAction.STAND,
        ("9", 8): GameAction.SPLIT, ("9", 9): GameAction.SPLIT, ("9", 10): GameAction.STAND,
        ("10", 2): GameAction.STAND, ("10", 3): GameAction.STAND, ("10", 4): GameAction.STAND,
        ("10", 5): GameAction.STAND, ("10", 6): GameAction.STAND, ("10", 7): GameAction.STAND,
        ("10", 8): GameAction.STAND, ("10", 9): GameAction.STAND, ("10", 10): GameAction.STAND,
        ("6", 2): GameAction.HIT, ("6", 3): GameAction.HIT, ("6", 4): GameAction.SPLIT,
        ("6", 5): GameAction.SPLIT, ("6", 6): GameAction.SPLIT, ("6", 7): GameAction.HIT,
        ("2", 2): GameAction.HIT, ("2", 3): GameAction.HIT, ("2", 4): GameAction.SPLIT,
        ("2", 5): GameAction.SPLIT, ("2", 6): GameAction.SPLIT, ("2", 7): GameAction.HIT,
        ("3", 2): GameAction.HIT, ("3", 3): GameAction.HIT, ("3", 4): GameAction.SPLIT,
        ("3", 5): GameAction.SPLIT, ("3", 6): GameAction.SPLIT, ("3", 7): GameAction.HIT,
        ("4", 2): GameAction.HIT, ("4", 3): GameAction.HIT, ("4", 4): GameAction.HIT,
        ("5", 2): GameAction.HIT, ("5", 3): GameAction.HIT, ("5", 4): GameAction.HIT,
        ("7", 2): GameAction.HIT, ("7", 3): GameAction.HIT, ("7", 4): GameAction.HIT,
    }
    
    @classmethod
    def get_action(cls, player_hand, dealer_upcard) -> GameAction:

        dealer_value = dealer_upcard.value
        
        if player_hand.size == 2 and player_hand.cards[0].rank == player_hand.cards[1].rank:
            pair_key = (player_hand.cards[0].rank, dealer_value)
            if pair_key in cls.PAIR_TABLE:
                action = cls.PAIR_TABLE[pair_key]
                if action == GameAction.SPLIT:
                    return GameAction.SPLIT
        
        player_value = player_hand.get_value()
        is_soft = player_hand.is_soft()
        
        if is_soft:
            key = (player_value, dealer_value)
            if key in cls.SOFT_TABLE:
                return cls.SOFT_TABLE[key]
            return GameAction.STAND
        
        key = (player_value, dealer_value)
        if key in cls.HARD_TABLE:
            return cls.HARD_TABLE[key]
        
        if player_value >= 17:
            return GameAction.STAND
        return GameAction.HIT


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