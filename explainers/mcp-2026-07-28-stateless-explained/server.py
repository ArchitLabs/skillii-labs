from typing import Annotated

from pydantic import BaseModel

from mcp.server import MCPServer
from mcp.server.mcpserver import AcceptedElicitation, Elicit, ElicitationResult, Resolve

mcp = MCPServer("notes")
FOLDERS = {"drafts": [], "team": ["plan.md", "retro.md"]}


class Confirm(BaseModel):
    ok: bool


async def confirm_delete(folder: str) -> Confirm | Elicit[Confirm]:
    """Ask the user only when the folder is not empty."""
    if not FOLDERS.get(folder):
        return Confirm(ok=True)
    return Elicit(f"{folder} has {len(FOLDERS[folder])} notes. Delete anyway?", Confirm)


@mcp.tool()
async def delete_folder(
    folder: str,
    confirm: Annotated[ElicitationResult[Confirm], Resolve(confirm_delete)],
) -> str:
    """Delete a notes folder, asking first when it is not empty."""
    match confirm:
        case AcceptedElicitation(data=Confirm(ok=True)):
            FOLDERS.pop(folder, None)
            return f"deleted {folder}"
        case _:
            return f"kept {folder}"


if __name__ == "__main__":
    mcp.run()
