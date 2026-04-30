
import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class GameConfig:
    initial_balance: int = 1000
    blackjack_payout: float = 1.5
    dealer_stand_threshold: int = 17
    min_bet: int = 10
    max_bet: int = 500
    deck_count: int = 6
    penetration: float = 0.75
    
    difficulty: str = "normal"
    
    gui_width: int = 1024
    gui_height: int = 768
    gui_title: str = "BlackJack Pro"
    
    db_path: str = "blackjack.db"
    
    log_level: str = "INFO"
    log_file: Optional[str] = "blackjack.log"
    
    @classmethod
    def from_env(cls) -> "GameConfig":
        return cls(
            initial_balance=int(os.getenv("BJ_INITIAL_BALANCE", 1000)),
            min_bet=int(os.getenv("BJ_MIN_BET", 10)),
            max_bet=int(os.getenv("BJ_MAX_BET", 500)),
            deck_count=int(os.getenv("BJ_DECK_COUNT", 6)),
            difficulty=os.getenv("BJ_DIFFICULTY", "normal")
        )
    
    def validate(self) -> bool:
        if self.min_bet < 1:
            raise ValueError("Мінімальна ставка має бути >= 1")
        if self.max_bet < self.min_bet:
            raise ValueError("Максимальна ставка має бути >= мінімальної")
        if self.deck_count < 1 or self.deck_count > 8:
            raise ValueError("Кількість колод має бути між 1 та 8")
        return True

config = GameConfig()