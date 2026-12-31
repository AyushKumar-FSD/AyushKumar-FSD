import unittest
from datetime import date, timedelta

from metro import puzzles


class MetroTest(unittest.TestCase):
    def test_daily_trip(self):
        platforms = set()
        winners = set()
        for i in range(365):
            platform, edges, winner, times = puzzles(date(2027, 1, 1) + timedelta(days=i))
            if i < 25:
                platforms.add(platform)
            winners.add(winner)
            ab, bd, ac, cd, bc = (edges[k] for k in ("AB", "BD", "AC", "CD", "BC"))
            totals = {"ABD": ab + bd, "ACD": ac + cd, "ABCD": ab + bc + cd, "ACBD": ac + bc + bd}
            self.assertEqual(totals.pop(winner), sum(times))
            self.assertLess(sum(times), min(totals.values()))
        self.assertEqual(len(platforms), 25)
        self.assertEqual(len(winners), 4)
