
from enum import Enum

class GameConstants:
    """Основні константи гри"""
    INITIAL_BALANCE = 1000
    MAX_BALANCE = 1000000
    BLACKJACK_PAYOUT = 1.5
    DEALER_STAND_THRESHOLD = 17
    MIN_BET = 10
    MAX_BET = 500
    DECK_COUNT = 6
    PENETRATION = 0.75
    
    MAX_MARTINGALE_MULTIPLIER = 8
    FIBONACCI_SEQUENCE = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    
    ANIMATION_DELAY = 500
    MESSAGE_DELAY = 1500

class CardConstants:
    """Константи для карт"""
    RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    SUITS = ["H", "D", "C", "S"]
    SUIT_SYMBOLS = {"H": "♥", "D": "♦", "C": "♣", "S": "♠"}
    
    RANK_VALUES = {
        "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9,
        "10": 10, "J": 10, "Q": 10, "K": 10, "A": 11
    }
    
    COUNT_VALUES = {
        "2": 1, "3": 1, "4": 1, "5": 1, "6": 1,
        "7": 0, "8": 0, "9": 0,
        "10": -1, "J": -1, "Q": -1, "K": -1, "A": -1
    }

class GameResult(Enum):
    """Результати гри"""
    WIN = "win"
    LOSS = "loss"
    PUSH = "push"
    BLACKJACK = "blackjack"
    BUST = "bust"

class GameAction(Enum):
    """Дії гравця"""
    HIT = "hit"
    STAND = "stand"
    DOUBLE = "double"
    SPLIT = "split"
    SURRENDER = "surrender"
    INSURANCE = "insurance"

class DifficultyLevel(Enum):
    """Рівні складності"""
    EASY = "easy"
    NORMAL = "normal"
    HARD = "hard"
    EXPERT = "expert"

DB_CONFIG = {
    "database": "blackjack.db",
    "timeout": 10,
    "check_same_thread": False
}

MESSAGES = {
    "welcome": "♠ ♥ ♣ ♦  ЛАСКАВО ПРОСИМО В BLACKJACK!  ♠ ♥ ♣ ♦",
    "game_over": "ГРА ЗАВЕРШЕНА!",
    "insufficient_funds": "Недостатньо коштів!",
    "invalid_bet": "Неправильна сума ставки!",
    "blackjack": "BLACKJACK!",
    "bust": "ПЕРЕБІР!",
    "dealer_bust": "Дилер перебрав!",
    "win": "ВИ ВИГРАЛИ!",
    "loss": "ВИ ПРОГРАЛИ!",
    "push": "НІЧИЯ!",
}