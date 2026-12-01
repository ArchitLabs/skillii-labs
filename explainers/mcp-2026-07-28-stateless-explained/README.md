# MCP 2026-07-28 Spec: Stateless MCP Explained

The lab from the SKILLii explainer *MCP 2026-07-28 Spec: Stateless MCP Explained*.

`server.py` is a tiny MCP server on the official Python SDK (`mcp` 2.3.0, `from mcp.server import MCPServer`) with
one tool, `delete_folder`. The tool asks the user to confirm only when the folder is not empty.

`wire.py` starts that server over stdio twice and writes raw JSON-RPC to it. For every message it sends (`->`) and
every reply it reads (`<-`) it prints one short line: the parts of that message the protocol change is about, read from
the message itself. `_meta` keys are shown without their `io.modelcontextprotocol/` prefix, and the sealed
`requestState` by its length. It pauses 1.5 s after each message so you can read along.

- **As a 2026-07-28 client.** No `initialize`, no session. It calls `server/discover`, then `tools/call` twice. Every
  request carries its protocol version and client capabilities in `_meta`. Deleting the non-empty folder comes back as
  `"resultType": "input_required"`, and the client retries the same call with `inputResponses` and the server's
  `requestState` (a multi round-trip request).
- **As a 2025-11-25 client.** The `initialize` handshake and `notifications/initialized` first, then the same tool call
  with no `_meta`. The same `server.py` answers both.

| Script | What it shows | Cost to run |
|---|---|---|
| `wire.py` | A 2026-07-28 exchange (discover, a call, a multi round-trip call) beside a 2025-11-25 handshake and call | free: no API key, no network |

## Run it

```
pip install -r requirements.txt   # mcp==2.3.0, Python 3.10 or later
python wire.py
```

To explore the same server in the MCP Inspector: `uv run mcp dev server.py` (needs `npx`).

## Recorded run

<!-- skillii-kit:run mcp-stateless-lab -->
Recorded run of `python wire.py` (1 Dec 2026):

```text
2026-07-28: no initialize, no session; every request carries _meta
-> 1 server/discover _meta[protocolVersion="2026-07-28", clientInfo, clientCapabilities]
<- 1 complete supportedVersions=["2026-07-28"] ttlMs=0 cacheScope="private" capabilities={"prompts": {"listChanged": true}, "resources": {"listChanged": true, "subscribe": true}, "tools": {"listChanged": true}} _meta[serverInfo]
-> 2 tools/call delete_folder {"folder": "drafts"} _meta[protocolVersion="2026-07-28", clientInfo, clientCapabilities]
<- 2 complete structuredContent={"result": "deleted drafts"} _meta[serverInfo]
-> 3 tools/call delete_folder {"folder": "team"} _meta[protocolVersion="2026-07-28", clientInfo, clientCapabilities]
<- 3 input_required elicitation/create "team has 2 notes. Delete anyway?" requestState=(358 chars) _meta[serverInfo]
-> 4 tools/call delete_folder {"folder": "team"} inputResponses=accept {"ok": true} requestState=(358 chars) _meta[protocolVersion="2026-07-28", clientInfo, clientCapabilities]
<- 4 complete structuredContent={"result": "deleted team"} _meta[serverInfo]
2025-11-25: initialize first, then calls on that connection
-> 1 initialize protocolVersion="2025-11-25" capabilities={"elicitation": {}} clientInfo={"name": "wire", "version": "1.0"}
<- 1 protocolVersion="2025-11-25" capabilities={"prompts": {"listChanged": false}, "resources": {"listChanged": false, "subscribe": false}, "tools": {"listChanged": false}} serverInfo={"name": "notes", "version": ""}
-> notifications/initialized
-> 2 tools/call delete_folder {"folder": "drafts"}
<- 2 structuredContent={"result": "deleted drafts"}
```

This lab makes no paid request.
<!-- /skillii-kit:run mcp-stateless-lab -->
