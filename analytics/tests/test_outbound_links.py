"""Checks the committed outbound links export lists each link once, with clicks."""

import json
import unittest
from collections import Counter
from pathlib import Path

OUTBOUND_LINKS_PATH = Path(__file__).parent.parent / "site" / "data" / "outbound_links.json"


class OutboundLinksTest(unittest.TestCase):
    def setUp(self) -> None:
        self.rows = json.loads(OUTBOUND_LINKS_PATH.read_text())

    def test_each_link_appears_once(self) -> None:
        repeated = [link for link, count in Counter(row["link"] for row in self.rows).items() if count > 1]
        self.assertEqual(repeated, [])

    def test_every_link_has_clicks(self) -> None:
        no_clicks = [row["link"] for row in self.rows if row["clicks"] <= 0]
        self.assertEqual(no_clicks, [])
