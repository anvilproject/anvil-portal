"""Checks which disease name `extract_names` keeps for an abbreviation with several names."""

import csv
import tempfile
import unittest
from pathlib import Path

from diseasecodes import extract_names

HEADER = "Abbrev\tFull text\tOccurences\r\n"
# `extract_names` drops the rows it cannot parse, and fails if there are none.
UNPARSED_ROW = ("DS-OTHER", "Not a disease-specific consent")


def mapping_for(rows: list[tuple[str, str]]) -> dict[str, str]:
    """Run `extract_names` on (abbreviation, consent text) rows and return the names it keeps."""
    with tempfile.TemporaryDirectory() as work_dir:
        source = Path(work_dir) / "consent.tsv"
        names = Path(work_dir) / "names.tsv"
        lines = [f"{abbrev}\t{text}\t1\r\n" for abbrev, text in [*rows, UNPARSED_ROW]]
        source.write_text(HEADER + "".join(lines), encoding="cp1252")
        extract_names(source, names)
        with names.open(newline="") as mapping:
            reader = csv.DictReader(mapping, delimiter="\t")
            return {row["Disease abbrev"]: row["Disease name"] for row in reader}


class ExtractNamesTest(unittest.TestCase):
    def test_keeps_the_most_common_name(self) -> None:
        rows = [
            ("DS-XD", "Disease-Specific (X Disease)"),
            ("DS-XD", "Disease-Specific (X Diseases)"),
            ("DS-XD-IRB", "Disease-Specific (X Diseases, IRB)"),
        ]
        self.assertEqual(mapping_for(rows), {"XD": "X Diseases"})

    def test_breaks_a_tie_with_the_alphabetically_first_name(self) -> None:
        rows = [
            ("DS-XD", "Disease-Specific (X Diseases)"),
            ("DS-XD", "Disease-Specific (X Disease)"),
        ]
        self.assertEqual(mapping_for(rows), {"XD": "X Disease"})


if __name__ == "__main__":
    unittest.main()
