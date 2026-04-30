
import unittest
from models.hand import Hand
from models.card import Card

class TestHand(unittest.TestCase):
    
    def setUp(self):
        self.hand = Hand()
        self.ace = Card("A", "H")
        self.king = Card("K", "S")
        self.two = Card("2", "D")
        self.ten = Card("10", "C")
    
    def test_add_card(self):
        self.hand.add_card(self.ace)
        self.assertEqual(len(self.hand), 1)
    
    def test_get_value_simple(self):
        self.hand.add_card(self.king)
        self.hand.add_card(self.two)
        self.assertEqual(self.hand.get_value(), 12)
    
    def test_get_value_with_ace(self):
        self.hand.add_card(self.ace)
        self.hand.add_card(self.king)
        self.assertEqual(self.hand.get_value(), 21)
    
    def test_get_value_with_two_aces(self):
        self.hand.add_card(self.ace)
        self.hand.add_card(self.ace)
        self.hand.add_card(self.king)
        self.assertEqual(self.hand.get_value(), 12)
    
    def test_is_blackjack(self):
        self.hand.add_card(self.ace)
        self.hand.add_card(self.king)
        self.assertTrue(self.hand.is_blackjack())
    
    def test_is_busted(self):
        self.hand.add_card(self.ten)
        self.hand.add_card(self.ten)
        self.hand.add_card(self.two)
        self.assertTrue(self.hand.is_busted())
    
    def test_can_split(self):
        self.hand.add_card(self.king)
        self.hand.add_card(self.king)
        self.assertTrue(self.hand.can_split())
    
    def test_clear(self):
        self.hand.add_card(self.ace)
        self.hand.clear()
        self.assertEqual(len(self.hand), 0)

if __name__ == "__main__":
    unittest.main()