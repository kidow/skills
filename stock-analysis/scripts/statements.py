"""Shared, read-only financial API and period helpers."""
import json
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def fetch(url, params=None, agent=None):
    headers = {"Accept": "application/json"}
    if agent:
        headers["User-Agent"] = agent
    try:
        request = Request(url + ("?" + urlencode(params) if params else ""), headers=headers)
        with urlopen(request, timeout=20) as response:
            return json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code}") from None
    except (OSError, ValueError) as exc:
        # Credentials may occur in query strings, redirects and error bodies.
        raise RuntimeError(type(exc).__name__) from None


def amount(value):
    try:
        return int(str(value).replace(",", "").strip())
    except ValueError:
        return None


def delta(current, previous):
    if current is not None and previous is not None:
        return current - previous


def emit(**result):
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
