import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cacheplain

class CachePlainTests(unittest.TestCase):
    def test_sentence(self):
        self.assertEqual(
            cacheplain.explain(120, 15),
            "Reused 120 cached tokens and computed 15 new tokens.",
        )

    def test_zero_reuse(self):
        self.assertIn("Reused 0", cacheplain.explain(0, 8))

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            cacheplain.explain(-1, 1)

    def test_bool_rejected(self):
        with self.assertRaises(TypeError):
            cacheplain.explain(True, 1)

if __name__ == "__main__":
    unittest.main()
