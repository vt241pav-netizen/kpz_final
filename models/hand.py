
from typing import List, Optional
from models.card import Card
from constants import CardConstants

class Hand:

    
    def __init__(self):
        self._cards: List[Card] = []
        self._is_soft: bool = False
    
    @property
    def cards(self) -> List[Card]:
        return self._cards.copy()
    
    @property
    def size(self) -> int:
        return len(self._cards)
    
    @property
    def is_empty(self) -> bool:
        return len(self._cards) == 0
    
    def add_card(self, card: Card) -> None:
        self._cards.append(card)
        self._update_soft_status()
    
    def remove_card(self, index: int = -1) -> Card:
        if not self._cards:
            raise IndexError("Немає карт для видалення")
        card = self._cards.pop(index)
        self._update_soft_status()
        return card
    
    def clear(self) -> None:
        self._cards.clear()
        self._is_soft = False
    
    def _update_soft_status(self) -> None:
        self._is_soft = self.has_ace() and self.get_hard_value() <= 21
    
    def get_hard_value(self) -> int:
        return sum(card.value for card in self._cards)
    
    def get_soft_value(self) -> int:
        value = self.get_hard_value()
        if self.has_ace() and value > 21:
            value -= 10
        return value
    
    def get_value(self) -> int:

        value = self.get_hard_value()
        aces = self.count_aces()
        
        while value > 21 and aces > 0:
            value -= 10
            aces -= 1
        
        return value
    
    def count_aces(self) -> int:
        return sum(1 for card in self._cards if card.is_ace)
    
    def has_ace(self) -> bool:
        return self.count_aces() > 0
    
    def is_blackjack(self) -> bool:
        return self.size == 2 and self.get_value() == 21
    
    def is_busted(self) -> bool:
        return self.get_value() > 21
    
    def is_soft(self) -> bool:
        return self._is_soft
    
    def can_split(self) -> bool:
        if self.size != 2:
            return False
        return self._cards[0].rank == self._cards[1].rank
    
    def can_double(self) -> bool:
        return self.size == 2
    
    def can_surrender(self) -> bool:
        return self.size == 2
    
    def get_possible_values(self) -> List[int]:
        base_value = self.get_hard_value()
        ace_count = self.count_aces()
        
        values = [base_value]
        for i in range(ace_count):
            values.append(base_value - (i + 1) * 10)
        
        return sorted(set(v for v in values if v >= 0))
    
    def __str__(self) -> str:
        if not self._cards:
            return "[]"
        return ", ".join(str(card) for card in self._cards)
    
    def __len__(self) -> int:
        return self.size
    
    def __getitem__(self, index: int) -> Card:
        return self._cards[index]


class HandHistory:
    
    def __init__(self):
        self._history: List[Hand] = []
    
    def add_hand(self, hand: Hand) -> None:
        new_hand = Hand()
        for card in hand.cards:
            new_hand.add_card(card)
        self._history.append(new_hand)
    
    def clear(self) -> None:
        self._history.clear()
    
    @property
    def history(self) -> List[Hand]:
        return self._history.copy()
    
    def get_last_hand(self) -> Optional[Hand]:
        if self._history:
            return self._history[-1]
        return None