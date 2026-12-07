from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from lobstrio import LobstrError

from tools.client import api_key, client, failed, fields, limit, options


class RunOperationTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        operation = str(tool_parameters.get("operation") or "").strip().strip("/")
        try:
            with client(api_key(self)) as lobstr:
                run = lobstr.run(
                    operation,
                    options(tool_parameters.get("options")),
                    fields=fields(tool_parameters.get("fields")),
                    limit=limit(tool_parameters.get("limit")),
                )
        except (LobstrError, ValueError) as err:
            raise failed(err) from err
        body = dict(run.to_dict())
        nxt = body.get("next")
        if nxt:  # the next page as this tool's own arguments, as the MCP server gives it
            body["next"] = {
                "operation": f"{nxt['source']}/{nxt['operation']}",
                "options": nxt.get("options") or {},
                **({"fields": ",".join(nxt["fields"])} if nxt.get("fields") else {}),
                **({"limit": nxt["limit"]} if nxt.get("limit") else {}),
            }
        yield self.create_json_message(body)
