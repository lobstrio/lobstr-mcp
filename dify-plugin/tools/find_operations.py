from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.client import LobstrTools, answer, api_key, client


class FindOperationsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        with client(api_key(self)) as lobstr:
            found = LobstrTools(lobstr).find_operations(str(tool_parameters.get("query") or ""))
        yield self.create_json_message(answer(found))
