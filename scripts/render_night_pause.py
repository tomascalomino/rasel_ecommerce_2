"""Suspend or restore the RaSel web service using the Render API."""

import argparse
import getpass
import json
import os
import sys
import time
from dataclasses import dataclass
from datetime import datetime
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener
from zoneinfo import ZoneInfo


@dataclass(frozen=True)
class Service:
    id: str
    branch: str
    health_url: str


SERVICES = {
    "production": Service("srv-d6c8lusr85hc73bk4r60", "main", "https://rasel.ar/healthz"),
    "staging": Service(
        "srv-d9o07b6417fc73e973ug", "bundle_work",
        "https://rasel-mp-staging.onrender.com/healthz",
    ),
}
BUENOS_AIRES = "America/Argentina/Buenos_Aires"


class NightPauseError(RuntimeError):
    """An operation did not complete or could not be verified."""


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def minutes_allowed(action, local_time):
    if action == "suspend":
        return local_time.hour == 4 and local_time.minute < 10
    return local_time.hour >= 5


def local_now():
    return datetime.now(ZoneInfo(BUENOS_AIRES))


class Render:
    def __init__(self, service, api_key):
        self.service = service
        self.headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}
        self.url = f"https://api.render.com/v1/services/{service.id}"
        self.http = build_opener(NoRedirect())

    def request(self, method, operation=""):
        endpoint = f"{self.url}/{operation}" if operation else self.url
        headers = dict(self.headers)
        if method == "POST":
            headers["Content-Type"] = "application/json"
        request = Request(
            endpoint, data=b"{}" if method == "POST" else None, method=method, headers=headers
        )
        try:
            with self.http.open(request, timeout=12) as response:
                if method == "GET" and response.status == 200:
                    return json.load(response)
                if method == "POST" and response.status == 202:
                    return None
                raise NightPauseError(f"Unexpected Render response: HTTP {response.status}.")
        except HTTPError as exc:
            raise NightPauseError(f"Render {operation or 'status'} returned HTTP {exc.code}.") from None
        except (URLError, TimeoutError, ValueError):
            raise NightPauseError(f"Render {operation or 'status'} could not be verified.") from None

    def state(self):
        service = self.request("GET")
        if (
            not isinstance(service, dict)
            or service.get("id") != self.service.id
            or service.get("branch") != self.service.branch
            or service.get("type") != "web_service"
        ):
            raise NightPauseError("Render returned a different service, branch or service type.")
        state = service.get("suspended")
        if state not in {"suspended", "not_suspended"}:
            raise NightPauseError("Render returned an unknown suspension state.")
        return state, service.get("suspenders")


def is_healthy(url):
    request = Request(f"{url}?render_check={time.time_ns()}", headers={"Cache-Control": "no-cache"})
    try:
        with build_opener(NoRedirect()).open(request, timeout=8) as response:
            return response.status == 200 and response.read(16).strip() == b"ok"
    except (URLError, TimeoutError):
        return False


def wait_until(check, timeout):
    end = time.monotonic() + timeout
    while True:
        if check():
            return True
        remaining = end - time.monotonic()
        if remaining <= 0:
            return False
        time.sleep(min(5, remaining))


def suspend(render, within_window=None):
    if render.state()[0] == "suspended":
        print("Render already reports the service as suspended.")
        return
    if within_window is not None and not within_window():
        print("The suspension window closed before the request could be sent.")
        return
    render.request("POST", "suspend")
    if not wait_until(lambda: render.state()[0] == "suspended", timeout=40):
        raise NightPauseError("Render did not confirm suspension.")
    print("Render confirmed suspension.")


def resume(render):
    state, suspenders = render.state()
    if state == "suspended":
        if suspenders != ["user"]:
            raise NightPauseError("Render reports a suspension other than a user suspension.")
        render.request("POST", "resume")
        if not wait_until(lambda: render.state()[0] == "not_suspended", timeout=45):
            raise NightPauseError("Render did not confirm reactivation.")
    if not wait_until(lambda: is_healthy(render.service.health_url), timeout=95):
        raise NightPauseError("The web service did not return ok at /healthz.")
    print("Render is running and /healthz returned ok.")


def smoke_test(render):
    if not wait_until(lambda: is_healthy(render.service.health_url), timeout=95):
        raise NightPauseError("Staging must be healthy before the smoke test.")
    if render.state()[0] != "not_suspended":
        raise NightPauseError("Staging must be active before the smoke test.")
    try:
        suspend(render)
        if not wait_until(lambda: not is_healthy(render.service.health_url), timeout=25):
            raise NightPauseError("Staging continued to answer /healthz after suspension.")
        print("Staging stopped answering /healthz.")
    finally:
        resume(render)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=SERVICES)
    parser.add_argument("action", choices=("suspend", "resume", "resume-manual", "smoke"))
    args = parser.parse_args()
    if (args.action == "smoke") != (args.target == "staging"):
        parser.error("The smoke test is for staging. Other actions target production.")
    if args.action in {"suspend", "resume"} and not minutes_allowed(args.action, local_now()):
        print("Ignoring a scheduled run outside its allowable time in Buenos Aires.")
        return 0

    api_key = os.environ.get("RENDER_API_KEY", "").strip()
    if not api_key and args.action == "smoke" and sys.stdin.isatty():
        api_key = getpass.getpass("Temporary Render API key: ").strip()
    if not api_key:
        raise NightPauseError("RENDER_API_KEY is missing.")

    render = Render(SERVICES[args.target], api_key)
    if args.action == "suspend":
        suspend(render, within_window=lambda: minutes_allowed("suspend", local_now()))
    elif args.action == "smoke":
        smoke_test(render)
    else:
        resume(render)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except NightPauseError as error:
        raise SystemExit(str(error)) from None
