"""Checks that the analytics script imports, so a renamed or missing constant fails here."""

import unittest


class GenerateStaticSiteTest(unittest.TestCase):
    def test_imports(self) -> None:
        import generate_static_site

        self.assertTrue(callable(generate_static_site.main))
