import unittest
from decimal import Decimal

from src.discount import calculate_cart_total


class DiscountTest(unittest.TestCase):
    def test_bulk_threshold(self):
        self.assertEqual(calculate_cart_total(15000, 0, []), Decimal("15000"))
        self.assertEqual(
            calculate_cart_total(15001, 0, []), Decimal("12750.85")
        )

    def test_promos_in_input_order(self):
        self.assertEqual(
            calculate_cart_total(5000, 1, ["VIP", "SUMMER"]),
            Decimal("3880"),
        )
        self.assertEqual(
            calculate_cart_total(5000, 1, ["SUMMER", "VIP"]),
            Decimal("3928.5"),
        )

    def test_floor_and_unknown_promo(self):
        self.assertEqual(
            calculate_cart_total(1000, 2, ["SUMMER", "SUMMER", "VIP"]),
            Decimal("700"),
        )
        self.assertEqual(
            calculate_cart_total(1000, 2, ["NOVALUE"]), Decimal("930")
        )
        self.assertEqual(calculate_cart_total(0, 0, []), Decimal("0"))

    def test_invalid_input(self):
        for args in [
            ("bad", 0, []),
            ("NaN", 0, []),
            (-1, 0, []),
            (1000, 3, []),
            (1000, True, []),
            (1000, 1, "VIP"),
            (1000, 1, [1]),
        ]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                calculate_cart_total(*args)
