"""Check which GitHub responses establish that a public repository is unavailable."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from collect_repository_activity import confirmed_unavailable


class RepositoryAvailabilityTests(unittest.TestCase):
    def test_missing_or_explicitly_blocked_repository(self):
        self.assertTrue(confirmed_unavailable({"rest_http_status": 404}))
        self.assertTrue(confirmed_unavailable({
            "rest_http_status": 403, "rest_message": "Repository access blocked", "block_reason": "tos",
        }))

    def test_permissions_rate_limits_and_incomplete_responses_need_retry(self):
        for status, message in ((403, "API rate limit exceeded"), (403, "Resource not accessible by integration"),
                                (403, "Repository access blocked"), (401, "Bad credentials"), (503, "Service Unavailable")):
            with self.subTest(status=status, message=message):
                self.assertFalse(confirmed_unavailable({"rest_http_status": status, "rest_message": message}))
