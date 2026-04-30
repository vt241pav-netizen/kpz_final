
import random
from typing import List, Optional
from models.card import Card
from constants import CardConstants, GameConstants
from exceptions import DeckEmptyError

class DeckFactory:
    
    @staticmethod
    def create_standard_deck() -> List[Card]:
        deck = []
        for suit in CardConstants.SUITS:
            for rank in CardConstants.RANKS:
                deck.append(Card(rank, suit))
        return deck
    
    @staticmethod
    def create_multiple_decks(count: int = 6) -> List[Card]:
        if count < 1 or count > 8:
            raise ValueError(f"Кількість колод має бути між 1 та 8, отримано: {count}")
        
        deck = []
        for _ in range(count):
            deck.extend(DeckFactory.create_standard_deck())
        return deck
    
    @staticmethod
    def create_filtered_deck(exclude_cards: List[Card] = None) -> List[Card]:
        deck = DeckFactory.create_standard_deck()
        if exclude_cards:
            exclude_set = {(c.rank, c.suit) for c in exclude_cards}
            deck = [c for c in deck if (c.rank, c.suit) not in exclude_set]
        return deck


class Shoe:
    
    def __init__(self, deck_count: int = GameConstants.DECK_COUNT):
        self._deck_count = deck_count
        self._penetration = GameConstants.PENETRATION
        self._cards: List[Card] = []
        self._discard_pile: List[Card] = []
        self._initial_size = 0
        self._reshuffle_count = 0
        self._initialize()
    
    def _initialize(self) -> None:
        self._cards = DeckFactory.create_multiple_decks(self._deck_count)
        random.shuffle(self._cards)
        self._initial_size = len(self._cards)
        self._discard_pile.clear()
        self._reshuffle_count = 0
    
    @property
    def cards_remaining(self) -> int:
        return len(self._cards)
    
    @property
    def cards_used(self) -> int:
        return self._initial_size - len(self._cards)
    
    @property
    def usage_percentage(self) -> float:
        if self._initial_size == 0:
            return 0
        return (self.cards_used / self._initial_size) * 100
    
    def needs_shuffle(self) -> bool:
        threshold = self._initial_size * (1 - self._penetration)
        return len(self._cards) < threshold
    
    def draw(self) -> Card:
        if self.needs_shuffle():
            self.shuffle()
        
        if not self._cards:
            raise DeckEmptyError("Колода порожня!")
        
        card = self._cards.pop()
        self._discard_pile.append(card)
        return card
    
    def shuffle(self) -> None:
        self._cards.extend(self._discard_pile)
        self._discard_pile.clear()
        random.shuffle(self._cards)
        self._reshuffle_count += 1
    
    def burn_card(self) -> Card:
        if not self._cards:
            raise DeckEmptyError("Немає карт для спалювання")
        return self._cards.pop()
    
    def peek(self) -> Optional[Card]:
        if self._cards:
            return self._cards[-1]
        return None
    
    def get_statistics(self) -> dict:
        return {
            "deck_count": self._deck_count,
            "initial_size": self._initial_size,
            "cards_remaining": self.cards_remaining,
            "cards_used": self.cards_used,
            "usage_percentage": round(self.usage_percentage, 2),
            "reshuffle_count": self._reshuffle_count,
            "needs_shuffle": self.needs_shuffle()
        }
    
    def reset(self) -> None:
        self._initialize()


class ShoeManager:
    
    _instance: Optional['ShoeManager'] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self._shoe: Optional[Shoe] = None
        self._deck_count = GameConstants.DECK_COUNT
    
    def initialize(self, deck_count: int = None) -> None:
        if deck_count:
            self._deck_count = deck_count
        self._shoe = Shoe(self._deck_count)
    
    @property
    def shoe(self) -> Shoe:
        if self._shoe is None:
            self.initialize()
        return self._shoe
    
    def reset(self) -> None:
        if self._shoe:
            self._shoe.reset()