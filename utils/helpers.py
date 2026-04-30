
import os
import time
import sys
from typing import Tuple

def format_currency(amount: int) -> str:
    return f"${amount:,}"

def validate_bet(bet: int, balance: int, min_bet: int, max_bet: int) -> Tuple[bool, str]:
    if bet < min_bet:
        return False, f"Мінімальна ставка: ${min_bet}"
    if bet > max_bet:
        return False, f"Максимальна ставка: ${max_bet}"
    if bet > balance:
        return False, f"Недостатньо коштів! Баланс: ${balance}"
    return True, "OK"

def get_card_emoji(card) -> str:
    suits_emoji = {"H": "♥️", "D": "♦️", "C": "♣️", "S": "♠️"}
    return f"{card.rank}{suits_emoji.get(card.suit, '')}"

def delay_print(text: str, delay: float = 0.03) -> None:
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def clear_screen() -> None:
    os.system('cls' if os.name == 'nt' else 'clear')

def safe_int_input(prompt: str, default: int = None) -> int:
    while True:
        try:
            value = input(prompt)
            if not value and default is not None:
                return default
            return int(value)
        except ValueError:
            print("Будь ласка, введіть число!")

def calculate_win_rate(wins: int, total: int) -> float:
    if total == 0:
        return 0.0
    return round((wins / total) * 100, 2)