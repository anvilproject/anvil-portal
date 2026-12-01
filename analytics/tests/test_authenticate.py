"""Tests for `analytics.api.authenticate`, run offline against a local token endpoint."""

import base64
import hashlib
import json
import os
import tempfile
import threading
import unittest
import urllib.request
import zlib
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass, field
from functools import partial, partialmethod
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock
from urllib.parse import parse_qs, urlencode, urlsplit

from google_auth_oauthlib.flow import InstalledAppFlow
from oauthlib.oauth2.rfc6749.errors import MismatchingStateError

import analytics.api as ga

SECRET_NAME = "TEST_ANALYTICS_CLIENT_SECRET_PATH"
CLIENT_ID = "test-client-id"
CLIENT_SECRET = "test-client-secret"
AUTH_CODE = "test-authorization-code"
SCOPE = "https://www.googleapis.com/auth/analytics.readonly"
TOKEN_RESPONSE = {
    "access_token": "test-access-token",
    "expires_in": 3599,
    "refresh_token": "test-refresh-token",
    "scope": SCOPE,
    "token_type": "Bearer",
}
CHUNK_SIZE = 16
AUTH_TIMEOUT_SECONDS = 30


def first_values(query: str) -> dict[str, str]:
    return {k: v[0] for k, v in parse_qs(query).items()}


@dataclass(frozen=True)
class TokenRequest:
    """A request the flow sent to the token endpoint."""

    authorization: str
    params: dict[str, str]


class TokenHandler(BaseHTTPRequestHandler):
    """Answers token requests with a chunked, deflate-encoded token, and records each one."""

    protocol_version = "HTTP/1.1"

    def __init__(self, token_requests: list[TokenRequest], *args, **kwargs) -> None:
        self.token_requests = token_requests
        super().__init__(*args, **kwargs)

    def do_POST(self) -> None:
        length = int(self.headers["Content-Length"])
        body = self.rfile.read(length).decode()
        self.token_requests.append(
            TokenRequest(
                authorization=self.headers["Authorization"],
                params=first_values(body),
            )
        )
        content = zlib.compress(json.dumps(TOKEN_RESPONSE).encode())
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Encoding", "deflate")
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()
        for start in range(0, len(content), CHUNK_SIZE):
            chunk = content[start : start + CHUNK_SIZE]
            self.wfile.write(b"%x\r\n%s\r\n" % (len(chunk), chunk))
        self.wfile.write(b"0\r\n\r\n")

    def log_message(self, format: str, *args: object) -> None:
        pass


@dataclass
class FakeBrowser:
    """Stands in for the user's browser: records the consent URL and follows Google's redirect."""

    executor: ThreadPoolExecutor
    state_override: str | None = None
    auth_params: dict[str, str] = field(default_factory=dict)
    redirect: Future[bytes] | None = None

    def open(self, url: str, new: int = 0, autoraise: bool = True) -> bool:
        self.auth_params = first_values(urlsplit(url).query)
        state = self.state_override or self.auth_params["state"]
        redirect = (
            self.auth_params["redirect_uri"]
            + "?"
            + urlencode({"code": AUTH_CODE, "scope": SCOPE, "state": state})
        )
        self.redirect = self.executor.submit(
            lambda: urllib.request.urlopen(redirect, timeout=10).read()
        )
        return True


class AuthenticateTest(unittest.TestCase):
    def setUp(self) -> None:
        self.token_requests: list[TokenRequest] = []
        token_server = self.enterContext(
            ThreadingHTTPServer(("127.0.0.1", 0), partial(TokenHandler, self.token_requests))
        )
        threading.Thread(
            target=token_server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True
        ).start()
        self.addCleanup(token_server.shutdown)
        base_url = f"http://127.0.0.1:{token_server.server_port}"
        self.token_uri = f"{base_url}/token"
        self.executor = self.enterContext(ThreadPoolExecutor(max_workers=1))

        secrets = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        json.dump(
            {
                "installed": {
                    "auth_uri": f"{base_url}/auth",
                    "client_id": CLIENT_ID,
                    "client_secret": CLIENT_SECRET,
                    "redirect_uris": ["http://localhost"],
                    "token_uri": self.token_uri,
                }
            },
            secrets,
        )
        secrets.close()
        self.addCleanup(os.remove, secrets.name)
        # oauthlib refuses a plain-HTTP token endpoint unless this is set.
        self.enterContext(
            mock.patch.dict(
                os.environ,
                {SECRET_NAME: secrets.name, "OAUTHLIB_INSECURE_TRANSPORT": "1"},
            )
        )
        self.enterContext(mock.patch.object(ga, "next_port", None))
        self.enterContext(mock.patch.object(ga, "default_service_system", None))

    def run_authenticate(self, browser: FakeBrowser) -> tuple:
        # Bounds the wait for the redirect, so a failed redirect fails the test instead of hanging it.
        run_local_server = partialmethod(
            InstalledAppFlow.run_local_server, timeout_seconds=AUTH_TIMEOUT_SECONDS
        )
        try:
            with (
                mock.patch("webbrowser.get", return_value=browser),
                mock.patch.object(InstalledAppFlow, "run_local_server", run_local_server),
            ):
                return ga.authenticate(SECRET_NAME, ga.ga4_service_params, port=0)
        finally:
            # Raises the redirect's own error, if it failed.
            if browser.redirect is not None:
                browser.redirect.result()

    def test_exchanges_the_redirect_code_for_credentials(self) -> None:
        browser = FakeBrowser(self.executor)

        service, _query, _params, credentials = self.run_authenticate(browser)

        auth = browser.auth_params
        self.assertEqual(auth["response_type"], "code")
        self.assertEqual(auth["client_id"], CLIENT_ID)
        self.assertEqual(auth["scope"], SCOPE)
        self.assertEqual(auth["code_challenge_method"], "S256")
        self.assertTrue(auth["redirect_uri"].startswith("http://localhost:"))

        [token_request] = self.token_requests
        basic = base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET}".encode()).decode()
        self.assertEqual(token_request.authorization, f"Basic {basic}")
        params = token_request.params
        self.assertEqual(params["grant_type"], "authorization_code")
        self.assertEqual(params["code"], AUTH_CODE)
        self.assertEqual(params["redirect_uri"], auth["redirect_uri"])
        challenge = (
            base64.urlsafe_b64encode(
                hashlib.sha256(params["code_verifier"].encode()).digest()
            )
            .decode()
            .rstrip("=")
        )
        self.assertEqual(challenge, auth["code_challenge"])

        self.assertEqual(credentials.token, TOKEN_RESPONSE["access_token"])
        self.assertEqual(credentials.refresh_token, TOKEN_RESPONSE["refresh_token"])
        self.assertEqual(credentials.client_id, CLIENT_ID)
        self.assertEqual(credentials.token_uri, self.token_uri)
        self.assertEqual(list(credentials.scopes), [SCOPE])
        self.assertIsNotNone(credentials.expiry)
        self.assertTrue(hasattr(service, "properties"))

    def test_rejects_a_redirect_with_the_wrong_state(self) -> None:
        browser = FakeBrowser(self.executor, state_override="forged-state")

        with self.assertRaises(MismatchingStateError):
            self.run_authenticate(browser)

        self.assertEqual(self.token_requests, [])


if __name__ == "__main__":
    unittest.main()
