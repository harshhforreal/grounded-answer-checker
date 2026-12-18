import unittest

from grounded_checker import check_answer


class CheckerTests(unittest.TestCase):
    def test_supported_claim(self):
        result = check_answer(
            "Returns are accepted within 30 days of purchase.",
            "Returns are accepted within 30 days of purchase.",
        )
        self.assertEqual(result[0]["verdict"], "SUPPORTED")

    def test_partial_claim(self):
        result = check_answer(
            "Returns are accepted within 30 days of purchase.",
            "Returns are accepted within 30 days of purchase online.",
        )
        self.assertEqual(result[0]["verdict"], "PARTIAL")

    def test_unsupported_claim(self):
        result = check_answer(
            "Returns are accepted within 30 days of purchase.",
            "Shipping costs are always refunded.",
        )
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")


if __name__ == "__main__":
    unittest.main()
