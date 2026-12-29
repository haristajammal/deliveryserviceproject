import unittest
from fee import calculate_fee

class TestCalculateFee(unittest.TestCase):
    def test_standard_fee(self):
        self.assertEqual(calculate_fee("standard", 3), 300)

    def test_express_fee(self):
        self.assertEqual(calculate_fee("express", 2), 400)

    def test_priority_fee(self):
        self.assertEqual(calculate_fee("priority", 1), 150)

    def test_unknown_type(self):
        with self.assertRaises(ValueError):
            calculate_fee("overnight", 1)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            calculate_fee("standard", 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_fee("express", -1)