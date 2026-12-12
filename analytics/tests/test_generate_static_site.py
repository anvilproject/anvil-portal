"""Checks that the analytics script imports, and which sections `main` turns off."""

import os
import unittest
from unittest import mock


class GenerateStaticSiteTest(unittest.TestCase):
    def test_imports(self) -> None:
        import generate_static_site

        self.assertTrue(callable(generate_static_site.main))

    def test_main_groups_duos_links_without_regard_to_case(self) -> None:
        import generate_static_site

        with (
            mock.patch.dict(os.environ),
            mock.patch.object(generate_static_site.ga, "authenticate"),
            mock.patch.object(generate_static_site, "generate_site") as generate_site,
        ):
            generate_static_site.main()

        self.assertEqual(generate_site.call_args.kwargs["case_insensitive_link_hosts"], ["duos.org"])

    def test_main_turns_off_filter_selections_and_file_downloads(self) -> None:
        import generate_static_site

        with (
            mock.patch.dict(os.environ),
            mock.patch.object(generate_static_site.ga, "authenticate"),
            mock.patch.object(generate_static_site, "generate_site") as generate_site,
        ):
            generate_static_site.main()

        kwargs = generate_site.call_args.kwargs
        self.assertIs(kwargs["filter_selections"], False)
        self.assertIs(kwargs["file_downloads"], False)
        self.assertIs(kwargs.get("file_download_events", True), True)
