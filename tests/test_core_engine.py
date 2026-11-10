import unittest
from core_engine import generate_diceware_passphrase

class TestSecure(unittest.TestCase):
    def test_diceware(self):
        words = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta"]
        res = generate_diceware_passphrase(words, 4)
        self.assertEqual(res["word_count"], 4)
        self.assertGreater(res["entropy_bits"], 10)

if __name__ == "__main__":
    unittest.main()
