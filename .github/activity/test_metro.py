import unittest
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

from daily import JOKES, QUOTES
from metro import puzzles, render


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

    def test_daily_cards_match_text_mode(self):
        with TemporaryDirectory() as folder:
            dest = Path(folder)
            for i in range(max(len(QUOTES), len(JOKES))):
                day = date(2027, 1, 1) + timedelta(days=i)
                render(day, dest)
                card = ElementTree.parse(dest / "daily.svg")
                title = card.findtext("{*}title")
                text = (dest / "midnight-metro.md").read_text(encoding="utf-8")
                for entries in (QUOTES, JOKES):
                    message = " ".join(entries[day.toordinal() % len(entries)])
                    self.assertIn(message, title)
                    self.assertIn(message, text)
