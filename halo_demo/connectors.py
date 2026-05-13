from __future__ import annotations

from .contracts import Capability


class CapabilityRegistry:
    """Small static registry for the public demo."""

    def __init__(self) -> None:
        self._capabilities: dict[str, Capability] = {
            "mcp.connector.mock": Capability(
                name="mcp.connector.mock",
                description="Mock MCP-style connector used for safe tool routing.",
                risk="low",
            ),
            "browser.mock": Capability(
                name="browser.mock",
                description="Mock browser adapter. It does not open a browser or access the internet.",
                risk="approval_required",
            ),
            "file_transfer.mock": Capability(
                name="file_transfer.mock",
                description="Mock upload/download adapter. It does not move real files.",
                risk="approval_required",
            ),
            "powershell.mock": Capability(
                name="powershell.mock",
                description="Mock PowerShell adapter. It never runs shell commands.",
                risk="approval_required",
            ),
        }

    def get(self, name: str) -> Capability:
        return self._capabilities[name]

    def list_names(self) -> list[str]:
        return sorted(self._capabilities)

    def match_goal(self, goal: str) -> list[Capability]:
        text = goal.lower()
        matched: list[Capability] = [self._capabilities["mcp.connector.mock"]]

        if any(word in text for word in ["browser", "web", "internet", "page", "site", "url"]):
            matched.append(self._capabilities["browser.mock"])

        if any(word in text for word in ["download", "upload", "file", "transfer"]):
            matched.append(self._capabilities["file_transfer.mock"])

        if any(word in text for word in ["powershell", "shell", "command", "terminal"]):
            matched.append(self._capabilities["powershell.mock"])

        return matched
