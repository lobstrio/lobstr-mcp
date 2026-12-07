from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from lobstrio import LobstrError

from tools.client import api_key, client, failed


class SendFeedbackTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            with client(api_key(self)) as lobstr:
                sent = lobstr.feedback(
                    str(tool_parameters.get("message") or ""),
                    kind=tool_parameters.get("kind") or "other",
                    operation=tool_parameters.get("operation") or None,
                    run=tool_parameters.get("run_id") or None,
                )
        except LobstrError as err:
            raise failed(err) from err
        yield self.create_json_message(dict(sent))
