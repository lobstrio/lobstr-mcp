from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from lobstrio import LobstrError

from tools.client import api_key, client, failed


class GetBalanceTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            with client(api_key(self)) as lobstr:
                balance = lobstr.balance()
        except LobstrError as err:
            raise failed(err) from err
        yield self.create_json_message(dict(balance))
