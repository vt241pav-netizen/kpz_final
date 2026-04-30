
from typing import Tuple
from constants import GameConstants

class GameRules:
    
    @staticmethod
    def is_blackjack(hand) -> bool:
        return hand.size == 2 and hand.get_value() == 21
    
    @staticmethod
    def is_busted(hand) -> bool:
        return hand.get_value() > 21
    
    @staticmethod
    def compare_hands(player_hand, dealer_hand) -> str:
        player_value = player_hand.get_value()
        dealer_value = dealer_hand.get_value()
        
        if player_value > 21:
            return "loss"
        if dealer_value > 21:
            return "win"
        if player_value > dealer_value:
            return "win"
        if dealer_value > player_value:
            return "loss"
        return "push"
    
    @staticmethod
    def dealer_should_hit(dealer_hand) -> bool:
        """Чи повинен дилер брати карту"""
        return dealer_hand.get_value() < GameConstants.DEALER_STAND_THRESHOLD


class PayoutCalculator:
    
    @staticmethod
    def calculate_payout(bet: int, result: str, is_blackjack: bool = False) -> int:

        if result == "push":
            return bet
        elif result == "loss":
            return 0
        elif result == "win":
            if is_blackjack:
                return int(bet * (1 + GameConstants.BLACKJACK_PAYOUT))
            return bet * 2
        return 0
    
    @staticmethod
    def calculate_profit(bet: int, result: str, is_blackjack: bool = False) -> int:
        payout = PayoutCalculator.calculate_payout(bet, result, is_blackjack)
        return payout - bet