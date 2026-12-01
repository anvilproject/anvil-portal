"""Checks the CA bundle that the analytics script's HTTPS clients verify TLS against."""

import re
import ssl
import unittest
from types import SimpleNamespace

import certifi
import httplib2
import requests
from google.auth.credentials import AnonymousCredentials
from google_auth_httplib2 import AuthorizedHttp
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

import analytics.api as ga

GA4_SCOPES, GA4_API, GA4_VERSION = ga.ga4_service_params[:3]

# A placeholder client config; no real credentials are read or sent.
DUMMY_CLIENT = {
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "client_id": "test-client-id",
    "client_secret": "test-client-secret",
    "redirect_uris": ["http://localhost"],
    "token_uri": "https://oauth2.googleapis.com/token",
}

# Roots that Google's API and OAuth endpoints chain to.
GOOGLE_ROOTS = ("GTS Root R1", "GTS Root R3", "GTS Root R4")

# GHSA-6q48-6c7w-9gw2: intermediates under this root have compromised keys.
COMPROMISED_ROOT = "emSign ECC Root CA - G3"


def bundle_labels() -> set[str]:
    with open(certifi.where(), encoding="utf-8") as bundle:
        return set(re.findall(r'^# Label: "([^"]+)"', bundle.read(), re.M))


class CaBundleTest(unittest.TestCase):
    def test_oauth_token_exchange_verifies_against_certifi(self) -> None:
        flow = InstalledAppFlow.from_client_config(
            {"installed": DUMMY_CLIENT}, scopes=GA4_SCOPES
        )
        session = flow.oauth2session
        self.assertIsInstance(session, requests.Session)
        url = DUMMY_CLIENT["token_uri"]
        # Resolves `verify` the way `Session.request` does, including the CA bundle environment variables.
        verify = session.merge_environment_settings(url, {}, None, None, None)["verify"]
        conn = SimpleNamespace()
        session.get_adapter(url).cert_verify(conn, url, verify, None)
        self.assertEqual(conn.ca_certs, certifi.where())

    def test_ga4_client_verifies_against_certifi(self) -> None:
        service = build(GA4_API, GA4_VERSION, credentials=AnonymousCredentials())
        self.assertIsInstance(service._http, AuthorizedHttp)
        http = service._http.http
        self.assertIsInstance(http, httplib2.Http)
        self.assertFalse(http.disable_ssl_certificate_validation)
        conn = httplib2.HTTPSConnectionWithTimeout(
            "analyticsdata.googleapis.com", ca_certs=http.ca_certs
        )
        self.assertEqual(conn.ca_certs, certifi.where())

    def test_bundle_loads_and_trusts_google_roots(self) -> None:
        context = ssl.create_default_context(cafile=certifi.where())
        self.assertGreater(len(context.get_ca_certs()), 0)
        self.assertLessEqual(set(GOOGLE_ROOTS), bundle_labels())

    def test_bundle_drops_compromised_emsign_root(self) -> None:
        self.assertNotIn(
            COMPROMISED_ROOT,
            bundle_labels(),
            f"certifi {certifi.__version__} still bundles {COMPROMISED_ROOT}",
        )


if __name__ == "__main__":
    unittest.main()
