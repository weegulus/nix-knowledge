#!/usr/bin/env python3
"""Read-only MCP server over a cairn pack: recall, read, related. Stdlib only, newline-delimited JSON-RPC on stdio."""

import contextlib
import importlib.util
import io
import json
import re
import sys
from argparse import Namespace
from pathlib import Path

HERE = Path(__file__).resolve().parent
# importing cairn.py would otherwise leave a __pycache__ inside the pack
sys.dont_write_bytecode = True
# loaded by path so the server works from any cwd and under python -I
_spec = importlib.util.spec_from_file_location("cairn", HERE / "cairn.py")
cairn = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cairn)

# the revisions that open with an initialize handshake, per the mcp python SDK's HANDSHAKE_PROTOCOL_VERSIONS;
# 2026-07-28 has none, so every method also works statelessly. Clients (Codex sends 2025-06-18) get their own version echoed back.
HANDSHAKE_VERSIONS = ("2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25")
LEGACY_VERSION = HANDSHAKE_VERSIONS[-1]
NAME_OK = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
RELATED_CAP = 40
# without these a client must assume a tool may be destructive; Codex then asks approval for every recall
READ_ONLY = {"readOnlyHint": True, "openWorldHint": False}

TOOLS = [
    {
        "name": "recall",
        "description": (
            "Search the cairn knowledge base. Hand-written lessons rank first, then generated reference pages "
            "in their own block. Each hit shows name, one-line description and its related cairns. "
            "Run this before answering any nix or NixOS question, then read the hits that match."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search terms, e.g. 'fetchTree' or 'flake follows'"},
                "limit": {"type": "integer", "minimum": 1, "maximum": 20, "description": "Hits per block, default 8"},
            },
            "required": ["query"],
            "additionalProperties": False,
        },
    },
    {
        "name": "read",
        "description": "Return the full text of one cairn by exact name (frontmatter and body), as listed by recall.",
        "inputSchema": {
            "type": "object",
            "properties": {"name": {"type": "string", "description": "Cairn name, e.g. 'nix-reference'"}},
            "required": ["name"],
            "additionalProperties": False,
        },
    },
    {
        "name": "related",
        "description": (
            "List the cairns one cairn links to and the cairns that link back to it, with one-line descriptions. "
            f"Capped at {RELATED_CAP} per direction; the total is reported."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {"name": {"type": "string", "description": "Cairn name"}},
            "required": ["name"],
            "additionalProperties": False,
        },
    },
]


for _tool in TOOLS:
    _tool["annotations"] = READ_ONLY


class ToolError(Exception):
    pass


def tool_recall(args):
    query = args.get("query")
    if not isinstance(query, str) or not query.strip():
        raise ToolError("query must be a non-empty string")
    limit = args.get("limit", 8)
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 20:
        raise ToolError("limit must be an integer from 1 to 20")
    buf = io.StringIO()
    # the CLI's own output, so the server cannot rank differently from `cairn recall`
    with contextlib.redirect_stdout(buf):
        cairn.cmd_recall(Namespace(query=query, limit=limit))
    return buf.getvalue()


def tool_read(args):
    name = args.get("name")
    if not isinstance(name, str) or not NAME_OK.match(name):
        raise ToolError("name must be a cairn name such as 'nix-reference'")
    path = cairn.CAIRN_DIR / f"{name}.md"
    if not path.is_file():
        raise ToolError(f"no cairn named {name!r}; use recall to find names")
    return path.read_text()


def tool_related(args):
    name = args.get("name")
    if not isinstance(name, str) or not NAME_OK.match(name):
        raise ToolError("name must be a cairn name such as 'nix-reference'")
    by_name = {c["name"]: c for c in cairn.load_index()["cairns"]}
    if name not in by_name:
        raise ToolError(f"no cairn named {name!r}; use recall to find names")
    out = [c for c in by_name[name].get("related", []) if c in by_name]
    back = sorted(n for n, c in by_name.items() if name in c.get("related", []))

    def lines(title, names):
        rows = [f"{title} ({len(names)})"]
        for n in names[:RELATED_CAP]:
            rows.append(f"  {n}: {by_name[n].get('description', '')}")
        if len(names) > RELATED_CAP:
            rows.append(f"  ... {len(names) - RELATED_CAP} more")
        return rows

    return "\n".join(lines("links to", out) + lines("linked from", back))


HANDLERS = {"recall": tool_recall, "read": tool_read, "related": tool_related}


def reply(msg_id, result=None, error=None):
    msg = {"jsonrpc": "2.0", "id": msg_id}
    if error is not None:
        msg["error"] = error
    else:
        msg["result"] = result
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()


def handle(msg):
    method = msg.get("method")
    msg_id = msg.get("id")
    params = msg.get("params") or {}
    if msg_id is None:
        # a notification (initialized, cancelled, ...) gets no reply
        return
    if method == "initialize":
        asked = params.get("protocolVersion")
        reply(msg_id, {
            "protocolVersion": asked if asked in HANDSHAKE_VERSIONS else LEGACY_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "cairn", "version": "1"},
        })
    elif method == "ping":
        reply(msg_id, {})
    elif method == "tools/list":
        # no resultType: only the 2026-07-28 schemas define it and they say an absent one means "complete"
        reply(msg_id, {"tools": TOOLS})
    elif method == "tools/call":
        name = params.get("name")
        handler = HANDLERS.get(name)
        if handler is None:
            reply(msg_id, error={"code": -32602, "message": f"Unknown tool: {name}"})
            return
        try:
            text, is_error = handler(params.get("arguments") or {}), False
        except ToolError as e:
            text, is_error = str(e), True
        except Exception as e:
            text, is_error = f"{type(e).__name__}: {e}", True
        reply(msg_id, {"content": [{"type": "text", "text": text}], "isError": is_error})
    else:
        reply(msg_id, error={"code": -32601, "message": f"Method not found: {method}"})


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            reply(None, error={"code": -32700, "message": "Parse error"})
            continue
        if not isinstance(msg, dict):
            reply(None, error={"code": -32600, "message": "Invalid Request"})
            continue
        handle(msg)


if __name__ == "__main__":
    main()
