import argparse
import io
import unittest
from datetime import datetime
from unittest.mock import Mock, patch
from urllib.error import HTTPError

import render_night_pause as pause


class RenderNightPauseTests(unittest.TestCase):
    def setUp(self):
        self.render = Mock()
        self.render.service = pause.SERVICES["staging"]

    def test_suspension_ignores_delayed_runs(self):
        for hour, minute, allowed in ((3, 59, False), (4, 0, True), (4, 9, True), (4, 10, False), (5, 0, False)):
            with self.subTest(hour=hour, minute=minute):
                local_time = datetime(2026, 12, 4, hour, minute)
                self.assertEqual(pause.minutes_allowed("suspend", local_time), allowed)
        self.assertFalse(pause.minutes_allowed("resume", datetime(2026, 12, 4, 4, 59)))
        self.assertTrue(pause.minutes_allowed("resume", datetime(2026, 12, 4, 5, 0)))
        self.assertTrue(pause.minutes_allowed("resume", datetime(2026, 12, 4, 8, 0)))

    def test_suspension_rechecks_the_clock_after_reading_render_state(self):
        self.render.state.return_value = ("not_suspended", [])
        pause.suspend(self.render, within_window=lambda: False)
        self.render.request.assert_not_called()

    def test_production_cannot_run_the_unrestricted_smoke_test(self):
        with (
            patch.object(argparse.ArgumentParser, "parse_args", return_value=argparse.Namespace(
                target="production", action="smoke"
            )),
            patch("sys.stderr", new_callable=io.StringIO),
            patch.object(pause, "Render") as render,
            self.assertRaises(SystemExit) as result,
        ):
            pause.main()
        self.assertEqual(result.exception.code, 2)
        render.assert_not_called()

    def test_idempotent_suspend_skips_an_already_suspended_service(self):
        self.render.state.return_value = ("suspended", ["user"])
        pause.suspend(self.render)
        self.render.request.assert_not_called()

    @patch.object(pause, "is_healthy", return_value=True)
    def test_resume_retries_can_verify_an_already_restored_service(self, health):
        self.render.state.return_value = ("not_suspended", [])
        pause.resume(self.render)
        self.render.request.assert_not_called()
        health.assert_called_once_with(self.render.service.health_url)

    def test_resume_does_not_override_a_render_suspension(self):
        self.render.state.return_value = ("suspended", ["user", "billing"])
        with self.assertRaisesRegex(pause.NightPauseError, "other than a user suspension"):
            pause.resume(self.render)
        self.render.request.assert_not_called()

    @patch.object(pause, "is_healthy", return_value=True)
    def test_resume_restores_a_user_suspended_service(self, health):
        self.render.state.side_effect = [("suspended", ["user"]), ("not_suspended", [])]
        pause.resume(self.render)
        self.render.request.assert_called_once_with("POST", "resume")
        health.assert_called_once_with(self.render.service.health_url)

    @patch.object(pause, "is_healthy", side_effect=[True, False, True])
    def test_staging_smoke_verifies_the_entire_cycle(self, health):
        self.render.state.side_effect = [
            ("not_suspended", []), ("not_suspended", []), ("suspended", ["user"]),
            ("suspended", ["user"]), ("not_suspended", []),
        ]
        pause.smoke_test(self.render)
        self.assertEqual(self.render.request.call_args_list, [
            unittest.mock.call("POST", "suspend"),
            unittest.mock.call("POST", "resume"),
        ])
        self.assertEqual(health.call_count, 3)

    @patch.object(pause, "is_healthy", return_value=True)
    @patch.object(pause, "suspend", side_effect=pause.NightPauseError("suspend failed"))
    @patch.object(pause, "resume")
    def test_staging_smoke_restores_service_even_when_suspension_verification_fails(
        self, resume, suspend, health,
    ):
        self.render.state.return_value = ("not_suspended", [])
        with self.assertRaisesRegex(pause.NightPauseError, "suspend failed"):
            pause.smoke_test(self.render)
        resume.assert_called_once_with(self.render)

    def test_render_state_rejects_a_different_branch(self):
        render = pause.Render(self.render.service, "test-token")
        with (
            patch.object(render, "request", return_value={
                "id": self.render.service.id,
                "branch": "main",
                "type": "web_service",
                "suspended": "not_suspended",
            }),
            self.assertRaisesRegex(pause.NightPauseError, "different service, branch or service type"),
        ):
            render.state()

    def test_render_api_uses_exact_service_and_accepts_http_202(self):
        render = pause.Render(self.render.service, "test-token")
        response = Mock(status=202)
        with patch.object(render.http, "open") as http_open:
            http_open.return_value.__enter__.return_value = response
            render.request("POST", "resume")
            request = http_open.call_args.args[0]
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(request.full_url, f"https://api.render.com/v1/services/{self.render.service.id}/resume")
        self.assertEqual(request.get_header("Authorization"), "Bearer test-token")

    def test_render_errors_omit_response_body(self):
        render = pause.Render(self.render.service, "test-token")
        error = HTTPError(render.url, 403, "secret response", None, None)
        with (
            patch.object(render.http, "open", side_effect=error),
            self.assertRaisesRegex(pause.NightPauseError, r"^Render status returned HTTP 403\.$"),
        ):
            render.state()


if __name__ == "__main__":
    unittest.main()
