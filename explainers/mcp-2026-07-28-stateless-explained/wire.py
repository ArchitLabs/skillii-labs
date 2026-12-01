"""Talk to server.py over stdio: first as a 2026-07-28 client, then as a 2025-11-25 client."""
import json
import subprocess
import sys
import time

META = {
    "io.modelcontextprotocol/protocolVersion": "2026-07-28",
    "io.modelcontextprotocol/clientInfo": {"name": "wire", "version": "1.0"},
    "io.modelcontextprotocol/clientCapabilities": {"elicitation": {}},
}
SHOW = ["protocolVersion", "supportedVersions", "ttlMs", "cacheScope", "capabilities", "clientInfo", "serverInfo",
        "structuredContent"]
PAUSE = 1.5
WIDTH = 124   # the recorded terminal is about 128 columns: one message, one row


def show(k, v):
    """capabilities by their keys, clientInfo and serverInfo by name, anything else as JSON."""
    if k == "capabilities":
        return f"{k}={','.join(v)}"
    if k in ("clientInfo", "serverInfo"):
        return f"{k}={v['name']}"
    return f"{k}={json.dumps(v)}"


def brief(msg):
    """The parts of a message this lab is about, on one row; _meta keys lose their io.modelcontextprotocol/ prefix."""
    body = msg.get("params") or msg.get("result") or {}
    out = [str(msg.get("id", "")), msg.get("method", ""), body.get("name", ""), body.get("resultType", "")]
    out += [json.dumps(body["arguments"])] if "arguments" in body else []
    out += [show(k, body[k]) for k in SHOW if k in body]
    out += [f'{r["method"]} {json.dumps(r["params"]["message"])}' for r in body.get("inputRequests", {}).values()]
    out += [f'inputResponses={r["action"]} {json.dumps(r["content"])}' for r in body.get("inputResponses", {}).values()]
    out += [f'requestState=({len(body["requestState"])} chars)'] if "requestState" in body else []
    line = " ".join(p for p in out if p)
    meta = {k.split("/")[-1]: v for k, v in body.get("_meta", {}).items()}
    keys = [f"{k}={json.dumps(v)}" if k == "protocolVersion" else k for k, v in meta.items()]
    full = f"_meta[{', '.join(keys)}]"
    if keys:
        line += " " + (full if len(line) + len(full) + 4 <= WIDTH else "_meta[…]")
    return line


def start():
    return subprocess.Popen([sys.executable, "server.py"], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)


def send(server, msg):
    print("->", brief(msg), flush=True)
    server.stdin.write(json.dumps(msg) + "\n")
    server.stdin.flush()
    time.sleep(PAUSE)
    while "id" in msg:
        reply = json.loads(server.stdout.readline())
        if reply.get("id") == msg["id"]:
            print("<-", brief(reply), flush=True)
            time.sleep(PAUSE)
            return reply["result"]


def call(rid, folder, **extra):
    params = {"name": "delete_folder", "arguments": {"folder": folder}, **extra}
    return {"jsonrpc": "2.0", "id": rid, "method": "tools/call", "params": params}


print("2026-07-28: no initialize, no session; every request carries _meta")
new = start()
send(new, {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": META}})
send(new, call(2, "drafts", _meta=META))
ask = send(new, call(3, "team", _meta=META))
answers = {key: {"action": "accept", "content": {"ok": True}} for key in ask["inputRequests"]}
send(new, call(4, "team", _meta=META, inputResponses=answers, requestState=ask["requestState"]))
new.stdin.close()
new.wait()

print("2025-11-25: initialize first, then calls on that connection")
old = start()
send(old, {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2025-11-25", "capabilities": {"elicitation": {}},
    "clientInfo": {"name": "wire", "version": "1.0"}}})
send(old, {"jsonrpc": "2.0", "method": "notifications/initialized"})
send(old, call(2, "drafts"))
old.stdin.close()
old.wait()
