"""Exercise the call summary without opening archived data."""

import unittest

from Task3 import summarize


class DestinationTests(unittest.TestCase):
    def test_codes_and_denominator(self):
        rows = [
            ("(080)A", "(080)B", "t1", "5"),
            ("(080)B", "7012 sample", "t2", "1"),
            ("(080)B", "7012 sample", "t3", "1"),
            ("(080)C", "140sample", "t4", "5"),
            ("(011)D", "(080)A", "t5", "5"),
        ]
        self.assertEqual(summarize(iter(rows)), (["(080)", "140", "7012"], 25.0))

    def test_empty_log(self):
        self.assertEqual(summarize([]), ([], None))
