import unittest
from pricing_service import Pricing, StandardPolicy, ProPolicy


class TestPricingOCP(unittest.TestCase):
    def test_registered_policies(self):
        pricing = Pricing()
        pricing.register("BASIC", StandardPolicy())
        pricing.register("PRO", ProPolicy())

        self.assertEqual(pricing.price("BASIC", 100), 100)
        self.assertEqual(pricing.price("PRO", 100), 80)


if __name__ == "__main__":
    unittest.main()