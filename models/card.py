
from dataclasses import dataclass
from typing import Optional
from constants import CardConstants

@dataclass(frozen=True)
class Card:

    rank: str
    suit: str
    
    def __post_init__(self):
        if self.rank not in CardConstants.RANKS:
            raise ValueError(f"Неправильна номінал карти: {self.rank}")
        if self.suit not in CardConstants.SUITS:
            raise ValueError(f"Неправильна масть: {self.suit}")
    
    @property
    def value(self) -> int:
        return CardConstants.RANK_VALUES[self.rank]
    
    @property
    def count_value(self) -> int:
        return CardConstants.COUNT_VALUES[self.rank]
    
    @property
    def is_ace(self) -> bool:
        return self.rank == "A"
    
    @property
    def is_face_card(self) -> bool:
        return self.rank in ["J", "Q", "K"]
    
    @property
    def is_ten(self) -> bool:
        return self.rank == "10" or self.is_face_card
    
    def to_string(self, unicode_suits: bool = True) -> str:
        if unicode_suits:
            suit_symbol = CardConstants.SUIT_SYMBOLS.get(self.suit, self.suit)
        else:
            suit_symbol = self.suit
        return f"{self.rank}{suit_symbol}"
    
    def __str__(self) -> str:
        return self.to_string()
    
    def __repr__(self) -> str:
        return f"Card(rank='{self.rank}', suit='{self.suit}')"


class CardUtils:
    
    @staticmethod
    def get_card_image_path(card: Card) -> str:
        return f"assets/cards/{card.rank}_{card.suit}.png"
    
    @staticmethod
    def parse_from_string(card_str: str) -> Card:
        if not card_str:
            raise ValueError("Порожній рядок")
        
        suit_symbols = {v: k for k, v in CardConstants.SUIT_SYMBOLS.items()}
        
        if len(card_str) >= 2:
            last_char = card_str[-1]
            if last_char in suit_symbols:
                suit = suit_symbols[last_char]
                rank = card_str[:-1]
            elif last_char in CardConstants.SUITS:
                suit = last_char
                rank = card_str[:-1]
            else:
                raise ValueError(f"Невідома масть: {last_char}")
        else:
            raise ValueError(f"Неправильний формат карти: {card_str}")
        
        return Card(rank, suit)
    
    @staticmethod
    def create_deck_image_mapping() -> dict:
        mapping = {}
        for rank in CardConstants.RANKS:
            for suit in CardConstants.SUITS:
                card = Card(rank, suit)
                mapping[card.to_string()] = CardUtils.get_card_image_path(card)
        return mapping