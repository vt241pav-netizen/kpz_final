
import unittest
from models.card import Card
from constants import CardConstants

class TestCard(unittest.TestCase):
    
    def setUp(self):
        self.ace = Card("A", "H")
        self.king = Card("K", "S")
        self.two = Card("2", "D")
    
    def test_card_creation(self):
        self.assertEqual(self.ace.rank, "A")
        self.assertEqual(self.ace.suit, "H")
    
    def test_card_value(self):
        self.assertEqual(self.ace.value, 11)
        self.assertEqual(self.king.value, 10)
        self.assertEqual(self.two.value, 2)
    
    def test_card_is_ace(self):
        self.assertTrue(self.ace.is_ace)
        self.assertFalse(self.king.is_ace)
    
    def test_card_is_face_card(self):
        self.assertTrue(self.king.is_face_card)
        self.assertFalse(self.two.is_face_card)
    
    def test_card_string(self):
        self.assertIn("A", str(self.ace))
        self.assertIn("K", str(self.king))

if __name__ == "__main__":
    unittest.main()