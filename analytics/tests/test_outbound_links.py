"""Checks the committed outbound links export lists each link once, with clicks."""

import json
import unittest
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

from constants import CASE_INSENSITIVE_LINK_HOSTS

OUTBOUND_LINKS_PATH = Path(__file__).parent.parent / "site" / "data" / "outbound_links.json"


def _grouping_key(link: str) -> tuple[str, str, str, str, str]:
    parts = urlsplit(link)
    path = parts.path.lower() if parts.hostname in CASE_INSENSITIVE_LINK_HOSTS else parts.path
    return parts.scheme.lower(), parts.netloc.lower(), path, parts.query, parts.fragment


class OutboundLinksTest(unittest.TestCase):
    def setUp(self) -> None:
        self.rows = json.loads(OUTBOUND_LINKS_PATH.read_text())

    def test_each_link_appears_once(self) -> None:
        repeated = [link for link, count in Counter(row["link"] for row in self.rows).items() if count > 1]
        self.assertEqual(repeated, [])

    def test_every_link_has_clicks(self) -> None:
        no_clicks = [row["link"] for row in self.rows if row["clicks"] <= 0]
        self.assertEqual(no_clicks, [])

    def test_links_differing_only_in_ignored_case_appear_once(self) -> None:
        repeated = [key for key, count in Counter(_grouping_key(row["link"]) for row in self.rows).items() if count > 1]
        self.assertEqual(repeated, [])
