import unittest

from domain import analyse, EXAMPLE


class PrefixTests(unittest.TestCase):
    def test_case(self):
        result = analyse(EXAMPLE)
        self.assertFalse(result["equivalent"])
        self.assertEqual(result["prefix_power_difference"], 9)

    def test_aliases_and_exponents(self):
        for token in ["1u", "1µ", "1μ", "1e-6", "1e9f", " .001m "]:
            self.assertTrue(analyse({"reference": "1000n", "candidate": token})["equivalent"])

    def test_exact_and_bounded(self):
        number = "1" * 50
        self.assertFalse(analyse({"reference": number, "candidate": number[:-1] + "2"})["equivalent"])
        for token in ["1e1000", "10mm", "3 m", "NaN", "2x", ""]:
            self.assertIsNone(analyse({**EXAMPLE, "candidate": token})["equivalent"])
