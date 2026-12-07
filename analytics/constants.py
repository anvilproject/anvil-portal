# CHANGE THIS VALUE TO GENERATE A NEW REPORT
# The date of the current month to report on (yyyy-mm)
CURRENT_MONTH = "2026-11"

# FIXED CONFIGURATION — the values below do not change between monthly reports

ANVIL_PORTAL_ID = "368678391"

# Dates of known synthetic/bot traffic (headless-browser burst, likely a load test)
# to exclude from reports; see anvilproject/anvil-portal#4077. The 2026 dates are
# bursts of Chrome-on-Linux, direct, single-session, ~1%-engaged users; see #4377.
EXCLUDE_BOT_TRAFFIC_DATES = ["2025-02-10", "2026-10-18", "2026-11-12", "2026-11-13", "2026-11-14"]

HISTORIC_UA_DATA_PATH = "users_over_time_history.json"
SECRET_NAME = 'ANVIL_ANALYTICS_REPORTING_CLIENT_SECRET_PATH'
# GA4 audience, not a page filter; see "Audience filter" in readme.md.
TUTORIAL_AUDIENCE_FILTER = {"filter": {"fieldName": "audienceId", "numericFilter": {"operation": "EQUAL", "value": {"doubleValue": 5559548544}}}}
ANALYTICS_START = "2023-07-01"

OAUTH_PORT = 8082
