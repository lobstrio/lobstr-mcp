from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError
from lobstrio import LobstrError

from tools.client import client


class LobstrIoProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        """The key is checked by reading the account's balance: free, and it names a wrong key."""
        key = str(credentials.get("lobstr_api_key") or "").strip()
        if not key:
            raise ToolProviderCredentialValidationError("Your lobstr.io API key is missing: it is on https://app.lobstr.io/dashboard/api")
        try:
            with client(key) as lobstr:
                lobstr.balance()
        except LobstrError as err:
            raise ToolProviderCredentialValidationError(str(err)) from err
        except Exception as err:
            raise ToolProviderCredentialValidationError(f"lobstr.io could not be reached: {err}") from err
