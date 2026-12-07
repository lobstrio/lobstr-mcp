"""What the plugin's five tools share: a lobstr.io client for the key the user gave, and the
words of lobstr.io's MCP server (https://api.lobstr.io/v2/mcp) for their arguments."""

import json
from typing import Any, Optional

from lobstrio import Lobstr, __version__ as SDK_VERSION
from lobstrio._tools import LobstrTools, compact, error_text

VERSION = "0.1.0"  # the plugin's, as manifest.yaml says
USER_AGENT = f"lobstr-io-dify/{VERSION} lobstrio-python/{SDK_VERSION}"


class LobstrToolError(Exception):
    """A failed call, its message the API's error as JSON (message, doc_url): an agent reads it
    and changes its call, a workflow's node fails with it."""


def client(api_key: str) -> Lobstr:
    """A client for the key the user gave, never one from the environment."""
    return Lobstr(api_key=api_key, default_headers={"User-Agent": USER_AGENT}, max_retries=2)


def api_key(tool: Any) -> str:
    return str(tool.runtime.credentials.get("lobstr_api_key") or "").strip()


def answer(text: str) -> Any:
    """A LobstrTools answer (compact JSON text, an error included) as data, or the error raised."""
    data = json.loads(text)
    if isinstance(data, dict) and isinstance(data.get("error"), dict):
        raise LobstrToolError(text)
    return data


def failed(err: Exception) -> LobstrToolError:
    return LobstrToolError(error_text(err))


def options(value: Any) -> dict:
    """The operation's options: a JSON object, as the agent writes it or as a workflow passes it."""
    if value is None or value == "":
        return {}
    if isinstance(value, dict):
        return value
    try:
        parsed = json.loads(str(value))
    except ValueError as err:
        raise LobstrToolError(compact({"error": {"type": "invalid_request_error", "code": "invalid_options",
                                                 "message": f"options must be a JSON object: {err}"}})) from err
    if not isinstance(parsed, dict):
        raise LobstrToolError(compact({"error": {"type": "invalid_request_error", "code": "invalid_options",
                                                 "message": "options must be a JSON object, as {\"query\": \"bakeries in Austin, TX\"}"}}))
    return parsed


def fields(value: Any) -> Optional[list]:
    """The record fields asked: paths separated by commas, or a JSON list; none for every field."""
    if value is None or value == "":
        return None
    if isinstance(value, (list, tuple)):
        found = [str(v).strip() for v in value]
    else:
        text = str(value).strip()
        try:
            parsed = json.loads(text) if text.startswith("[") else None
        except ValueError:
            parsed = None
        found = [str(v).strip() for v in parsed] if isinstance(parsed, list) else text.split(",")
        found = [f.strip() for f in found]
    return [f for f in found if f] or None


def limit(value: Any) -> Optional[int]:
    if value is None or value == "" or isinstance(value, bool):
        return None
    try:
        number = int(float(value))
    except (TypeError, ValueError):
        return None
    return number if number > 0 else None


__all__ = ["LobstrTools", "LobstrToolError", "answer", "api_key", "client", "failed", "fields", "limit", "options"]
