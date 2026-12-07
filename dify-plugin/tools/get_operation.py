from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import LobstrTools, answer, api_key, client


class GetOperationTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        with client(api_key(self)) as lobstr:
            contract = LobstrTools(lobstr).get_operation(str(tool_parameters.get("operation") or ""))
        yield self.create_json_message(answer(contract))
