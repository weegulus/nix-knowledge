# Cairn Nix Pack

A portable slice of a Cairn knowledge base about **nix and its derivatives**: hand-written lessons (traps, mechanisms, measured results) plus a generated reference of the nix, Lix, Determinate and nixpkgs manuals, builtins, settings, `lib` and the Nix alternatives. Every cairn is a markdown file with TOML frontmatter and `[[links]]` to related cairns, so the whole thing is a web: search it from a terminal, or open it as a graph.

## Quickstart

```
git clone https://github.com/weegulus/nix-knowledge
cd nix-knowledge
python3 bin/cairn.py recall "flake lock"      # search, ranked, lessons first
python3 bin/cairn.py index                    # rebuild the search index
python3 bin/cairn.py vault                    # render vault/ for a notes app
```

The first `recall` builds `index/` (about a second); it is not tracked in git. The tool is one file with no dependencies beyond a Python whose standard library has `tomllib` (check with `python3 -c "import tomllib"`). It works from wherever you put the pack: it finds `cairns/` next to `bin/`, or use `CAIRN_ROOT=/path/to/pack`.

## How The Web Works

1. `recall` ranks cairns by name and tag over body, and prints each hit's `related` list.
2. Follow `related` by reading the next cairn, or open `vault/` as a vault in a notes app and use its graph view. `vault/` is rendered from `cairns/`, so never edit it; edit `cairns/` and run `vault` again.
3. Start at the hub, **nix-reference**. It describes the generated reference, and its last section lists every hand-written lesson.

`vault/` uses YAML frontmatter and `[[wikilinks]]`. It was built for ZenNotes; Obsidian reads the same format but that has not been tested here.

## Status Values

The hand-written lessons ship with `status = "migrated"`. That means what it says: the claim was true on the box it came from, on the date in `verified`, and has **not** been checked on yours. Treat every cairn as a lead. Reground it against your own system before acting on it, then run `python3 bin/cairn.py verify <name> --passed` to record that you did. The generated reference is a snapshot of 2026-12-08; check `nix --version` before trusting an availability table.

## Using It With An Agent

Copy `CLAUDE.md.template` into your project as `CLAUDE.md`, fill in the placeholders, and point the agent at this directory. The loop it describes: recall before acting, read the cairn, reground, then write a new cairn when you learn something. Any agent that can run Python and read markdown can use the pack the same way.

## Using It Through MCP

`bin/cairn-mcp.py` is a read-only MCP server over stdio. It needs nothing but Python and gives a client three tools: `recall` (the same ranking as the CLI), `read` (one cairn's full text by name) and `related` (what a cairn links to and what links back). All three are marked read-only, so clients do not ask for approval on each call. It finds `cairns/` next to `bin/`, so no environment variable is needed. It never writes a cairn; the only file it can touch is `index/`, which `recall` rebuilds when it is stale. Use absolute paths below.

| Client | Register it |
|---|---|
| Codex | `codex mcp add cairn -- python3 -I /path/to/pack/bin/cairn-mcp.py`, or in `~/.codex/config.toml`: `[mcp_servers.cairn]` with `command = "python3"` and `args = ["-I", "/path/to/pack/bin/cairn-mcp.py"]` |
| Pi | `pi mcp add cairn -- python3 -I /path/to/pack/bin/cairn-mcp.py`, then `pi mcp list` to check it connects. Tools appear as `mcp__cairn__recall` and so on |
| Hermes | in `~/.hermes/config.yaml`: `mcp_servers:` then `cairn:` with `command: "python3"` and `args: ["-I", "/path/to/pack/bin/cairn-mcp.py"]`, then `hermes mcp test cairn` |
| Claude Code and others | `{"mcpServers": {"cairn": {"command": "python3", "args": ["-I", "/path/to/pack/bin/cairn-mcp.py"]}}}` |

What was tested, and what was not:

- **Codex 0.174.0 and Pi 1.8.0** were run for real against the server: handshake, tool list and an actual tool call that returned a `recall` result. Their model endpoint was a local stand-in, so no account was involved.
- **Claude Code** made a real `recall` call through the server.
- **Hermes** was not run. Its documented stdio path uses the Python MCP SDK's client, and that client was run against the server in both its auto and legacy handshake modes, with a recall, an error case and `related` all working. Hermes's `hermes mcp test` is the check to run first.
- The server answers the handshake revisions 2024-11-05 through 2025-11-25 and replies "method not found" to the newer stateless `server/discover` probe, which Codex and Hermes send first and then fall back from. It does not implement the 2026-07-28 revision itself.

If a client will not take MCP at all, the CLI does the same job: `python3 bin/cairn.py recall "<topic>"`.

## Adding Your Own Cairns

Copy the frontmatter shape from any file in `cairns/` (full field list in `CAIRN.md`), put the lesson and the reason behind it in the body, and run `python3 bin/cairn.py index`. `python3 bin/cairn.py stamp <name>` records which Claude Code session a cairn came from, if you use Claude Code. It looks for logs under `~/.claude/projects/` in a directory named after the pack's path; if yours differs, set `CAIRN_SLUG` to the directory name, or `CAIRN_LOGS` to the logs root.

## What Was Left Out

Everything that was not nix: the original author's machine configuration, tooling, projects and session provenance. The `sources` blocks that point into the author's session logs were stripped, which is why imported cairns have none.

## Known Limits

- Only the lessons' technical claims were kept; they were generalized by rewriting and the rewrites were reviewed, but they were not re-verified on a second machine.
- The log-directory naming that `source`, `grep` and `stamp` rely on was confirmed only for paths made of letters, digits and `/`.

## License

The code in `bin/` is MIT (`LICENSE`). The hand-written cairns are CC-BY-SA-4.0 (`LICENSE-NOTES`). The generated reference copies text from Nix, Lix, Determinate Nix, nixpkgs and other projects, and that text keeps its upstream licence; `THIRD-PARTY.md` lists each source.
