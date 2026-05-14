import unittest
from app import get_sentiment

class TestSentimentModel(unittest.TestCase):
    def test_positive_input(self):
        result = get_sentiment("The service was excellent!")
        self.assertEqual(result['label'], 'POSITIVE')

    def test_negative_input(self):
        result = get_sentiment("I am very disappointed with the delay.")
        self.assertEqual(result['label'], 'NEGATIVE')

if _name_ == "_main_":
    unittest.main()
