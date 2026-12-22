#!/usr/bin/env python3
"""Minimal MCP (JSON-RPC over stdio) wrapper around tools/sec_kb.py.

No external deps. Exposes one tool: sec_kb_search. Run: python tools/mcp_server.py
"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def handle(msg):
    if msg.get("method") == "initialize":
        return {"jsonrpc": "2.0", "id": msg.get("id"), "result": {"protocolVersion": "2024-11-05",
               "capabilities": {"tools": {}}, "serverInfo": {"name": "sec-kb", "version": "0.1.0"}}}
    if msg.get("method") == "tools/list":
        return {"jsonrpc": "2.0", "id": msg.get("id"), "result": {"tools": [{
            "name": "sec_kb_search", "description": "Search SEC-KB technique dossiers.",
            "inputSchema": {"type": "object", "properties": {
                "query": {"type": "string"}, "tactic": {"type": "string"}, "cwe": {"type": "string"},
                "capec": {"type": "string"}, "owasp": {"type": "string"}, "limit": {"type": "integer", "default": 20}}}}]}}
    if msg.get("method") == "tools/call" and (msg.get("params") or {}).get("name") == "sec_kb_search":
        a = msg["params"].get("arguments") or {}
        if not isinstance(a, dict) or (a.get("query") is not None and not isinstance(a["query"], str)) \
                or any(a.get(f) is not None and not isinstance(a[f], str) for f in ("tactic", "cwe", "capec", "owasp")) \
                or (a.get("limit") is not None and (not isinstance(a["limit"], int) or isinstance(a["limit"], bool) or a["limit"] < 0)) \
                or any(isinstance(a.get(f), str) and a[f].startswith("-") for f in ("tactic", "cwe", "capec", "owasp")):
            return {"jsonrpc": "2.0", "id": msg.get("id"),
                    "error": {"code": -32602, "message": "invalid params: query/flags must be strings, limit an integer"}}
        limit = a.get("limit", 20)
        if limit is None: limit = 20
        cmd = [sys.executable, str(ROOT / "tools" / "sec_kb.py"), "search", "--json", "--limit", str(limit)]
        for flag in ("tactic", "cwe", "capec", "owasp"):
            if a.get(flag): cmd += [f"--{flag}", a[flag]]
        if a.get("query"): cmd += ["--"] + a["query"].split()  # flags first; -- stops option injection
        out = subprocess.run(cmd, capture_output=True, text=True)
        if out.returncode != 0:
            return {"jsonrpc": "2.0", "id": msg.get("id"),
                    "result": {"isError": True, "content": [{"type": "text", "text": out.stderr or out.stdout}]}}
        return {"jsonrpc": "2.0", "id": msg.get("id"),
                "result": {"content": [{"type": "text", "text": out.stdout or out.stderr}]}}
    if msg.get("method", "").startswith("notifications/"):
        return None
    return {"jsonrpc": "2.0", "id": msg.get("id"), "error": {"code": -32601, "message": "method not found"}}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        try: msg = json.loads(line)
        except json.JSONDecodeError: continue
        if not isinstance(msg, dict):
            print(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "invalid request: not a JSON object"}}), flush=True)
            continue
        try: resp = handle(msg)
        except Exception as e:  # never hang the client: answer, don't swallow
            resp = {"jsonrpc": "2.0", "id": msg.get("id"), "error": {"code": -32603, "message": f"internal error: {e}"}}
        if resp: print(json.dumps(resp), flush=True)


if __name__ == "__main__":
    main()
