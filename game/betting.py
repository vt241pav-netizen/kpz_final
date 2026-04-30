"""
Стратегії ставок
Патерн: Strategy Pattern
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from dataclasses import dataclass
from constants import GameConstants

class BettingStrategy(ABC):
    """Абстрактна стратегія ставок"""
    
    @abstractmethod
    def calculate_bet(self, balance: int, last_results: List[str]) -> int:
        pass
    
    @abstractmethod
    def reset(self) -> None:
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        pass


class FlatBettingStrategy(BettingStrategy):
    
    def __init__(self, base_bet: int = GameConstants.MIN_BET):
        self._base_bet = base_bet
    
    def calculate_bet(self, balance: int, last_results: List[str]) -> int:
        return min(self._base_bet, balance)
    
    def reset(self) -> None:
        pass
    
    @property
    def name(self) -> str:
        return "Flat Betting"


class MartingaleStrategy(BettingStrategy):

    def __init__(self, base_bet: int = GameConstants.MIN_BET, max_multiplier: int = 8):
        self._base_bet = base_bet
        self._max_multiplier = max_multiplier
        self._current_multiplier = 1
        self._consecutive_losses = 0
    
    def calculate_bet(self, balance: int, last_results: List[str]) -> int:
        if not last_results:
            self._consecutive_losses = 0
            self._current_multiplier = 1
        else:
            last_result = last_results[-1]
            if last_result == "loss":
                self._consecutive_losses += 1
                self._current_multiplier = min(self._current_multiplier * 2, self._max_multiplier)
            else:
                self._consecutive_losses = 0
                self._current_multiplier = 1
        
        bet = self._base_bet * self._current_multiplier
        return min(bet, balance)
    
    def reset(self) -> None:
        self._current_multiplier = 1
        self._consecutive_losses = 0
    
    @property
    def name(self) -> str:
        return "Martingale"


class AntiMartingaleStrategy(BettingStrategy):

    
    def __init__(self, base_bet: int = GameConstants.MIN_BET, max_multiplier: int = 8):
        self._base_bet = base_bet
        self._max_multiplier = max_multiplier
        self._current_multiplier = 1
        self._consecutive_wins = 0
    
    def calculate_bet(self, balance: int, last_results: List[str]) -> int:
        if not last_results:
            self._consecutive_wins = 0
            self._current_multiplier = 1
        else:
            last_result = last_results[-1]
            if last_result == "win":
                self._consecutive_wins += 1
                self._current_multiplier = min(self._current_multiplier * 2, self._max_multiplier)
            else:
                self._consecutive_wins = 0
                self._current_multiplier = 1
        
        bet = self._base_bet * self._current_multiplier
        return min(bet, balance)
    
    def reset(self) -> None:
        self._current_multiplier = 1
        self._consecutive_wins = 0
    
    @property
    def name(self) -> str:
        return "Anti-Martingale"


class FibonacciStrategy(BettingStrategy):

    def __init__(self, base_bet: int = GameConstants.MIN_BET):
        self._base_bet = base_bet
        self._sequence = GameConstants.FIBONACCI_SEQUENCE
        self._index = 0
    
    def calculate_bet(self, balance: int, last_results: List[str]) -> int:
        if not last_results:
            self._index = 0
        else:
            last_result = last_results[-1]
            if last_result == "loss":
                self._index = min(self._index + 1, len(self._sequence) - 1)
            else:
                self._index = max(0, self._index - 2)
        
        multiplier = self._sequence[self._index]
        bet = self._base_bet * multiplier
        return min(bet, balance)
    
    def reset(self) -> None:
        self._index = 0
    
    @property
    def name(self) -> str:
        return "Fibonacci"


class DAlenbertStrategy(BettingStrategy):

    
    def __init__(self, base_bet: int = GameConstants.MIN_BET):
        self._base_bet = base_bet
        self._current_unit = 1
        self._min_unit = 1
        self._max_unit = 10
    
    def calculate_bet(self, balance: int, last_results: List[str]) -> int:
        if not last_results:
            self._current_unit = 1
        else:
            last_result = last_results[-1]
            if last_result == "loss":
                self._current_unit = min(self._current_unit + 1, self._max_unit)
            else:
                self._current_unit = max(self._current_unit - 1, self._min_unit)
        
        bet = self._base_bet * self._current_unit
        return min(bet, balance)
    
    def reset(self) -> None:
        self._current_unit = 1
    
    @property
    def name(self) -> str:
        return "D'Alembert"


class PercentageStrategy(BettingStrategy):

    
    def __init__(self, percentage: float = 5.0, min_bet: int = GameConstants.MIN_BET):
        self._percentage = percentage
        self._min_bet = min_bet
    
    def calculate_bet(self, balance: int, last_results: List[str]) -> int:
        bet = int(balance * self._percentage / 100)
        return max(self._min_bet, min(bet, GameConstants.MAX_BET, balance))
    
    def reset(self) -> None:
        pass
    
    @property
    def name(self) -> str:
        return f"Percentage ({self._percentage}%)"


class OscarGrindStrategy(BettingStrategy):

    def __init__(self, base_bet: int = GameConstants.MIN_BET, target_profit: int = 100):
        self._base_bet = base_bet
        self._target_profit = target_profit
        self._current_bet = base_bet
        self._session_profit = 0
    
    def calculate_bet(self, balance: int, last_results: List[str]) -> int:
        if not last_results:
            self._current_bet = self._base_bet
            self._session_profit = 0
        else:
            last_result = last_results[-1]
            if last_result == "win":
                self._session_profit += self._current_bet
                if self._session_profit < self._target_profit:
                    self._current_bet = min(self._current_bet + self._base_bet, GameConstants.MAX_BET)
            else:
                pass
        
        return min(self._current_bet, balance)
    
    def reset(self) -> None:
        self._current_bet = self._base_bet
        self._session_profit = 0
    
    @property
    def name(self) -> str:
        return "Oscar's Grind"


class BettingStrategyFactory:
    
    @staticmethod
    def create_strategy(strategy_type: str, **kwargs) -> BettingStrategy:
        strategies = {
            "flat": FlatBettingStrategy,
            "martingale": MartingaleStrategy,
            "anti_martingale": AntiMartingaleStrategy,
            "fibonacci": FibonacciStrategy,
            "dalembert": DAlenbertStrategy,
            "percentage": PercentageStrategy,
            "oscar": OscarGrindStrategy
        }
        
        strategy_class = strategies.get(strategy_type.lower())
        if not strategy_class:
            raise ValueError(f"Невідома стратегія: {strategy_type}")
        
        return strategy_class(**kwargs)