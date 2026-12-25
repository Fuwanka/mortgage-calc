import unittest
from mortgage_calc import calculate_mortgage


class TestMortgageCalc(unittest.TestCase):
    def test_standard_mortgage(self):
        result = calculate_mortgage(3_000_000, 12.0, 20)
        self.assertEqual(result["monthly_payment"], 33032.58)
        self.assertGreater(result["overpayment"], 4_900_000)

    def test_zero_rate(self):
        result = calculate_mortgage(1_200_000, 0.0, 10)
        self.assertEqual(result["monthly_payment"], 10000.0)
        self.assertEqual(result["overpayment"], 0.0)

    def test_invalid_principal(self):
        with self.assertRaises(ValueError):
            calculate_mortgage(100000, 10.0, 15)


if __name__ == "__main__":
    unittest.main()