import unittest
from model import train_model, predict

class TestModel(unittest.TestCase):
    def setUp(self):
        self.model = train_model()
    def test_positive(self):
        self.assertEqual(predict(self.model, "wonderful brilliant amazing movie")[0], "positive")
    def test_negative(self):
        self.assertEqual(predict(self.model, "terrible awful boring movie")[0], "negative")
    def test_empty(self):
        with self.assertRaises(ValueError):
            predict(self.model, "  ")

if __name__ == "__main__":
    unittest.main()
