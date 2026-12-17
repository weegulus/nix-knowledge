# Cairn: Operating Manual

Cairn is a provenance-tracked knowledge base. Every lesson is a flat markdown file in `cairns/` that can carry a pointer back to the exact session-log moment it was learned. The point: an agent with no context loaded can find out whether a topic has been touched before, walk back into the raw log to reconstruct it, and check it against the real machine before acting.

## The Loop

1. `cairn recall <topic>`: ranked cairns, their source anchors, and how stale each is. The cold entry point; it answers "have we touched this, or anything near it?"
2. Read the cairn. Note its `status` and how old `verified` is.
3. `cairn source <session> <uuid>`: slice the real log moment the lesson came from. Only works for cairns you stamped yourself; imported cairns carry no sources.
4. **Reground.** A cairn is a point-in-time claim, not live state. Verify the load-bearing parts against the real machine now. Reality wins.
5. Apply. Learned something new, or found drift? Write or fix the cairn and `cairn stamp` it.

## The Tool (`bin/cairn.py`)

Run it with `python3 bin/cairn.py <command>`. `CAIRN_ROOT` overrides the pack location, `CAIRN_LOGS` the Claude Code logs root (default `~/.claude/projects`) and `CAIRN_SLUG` the log directory name derived from the pack path.

- `recall <query> [--limit N]`: search the index, name and tags weighted over body. Hand-written lessons print first; generated reference cairns (tag ending `-generated`) print in a separate block below. A missing or stale index is rebuilt automatically.
- `index`: rebuild `index/cairn-index.json` from `cairns/` and refresh an existing vault.
- `source <session> <uuid> [--up N --down N]`: reconstruct a moment from a log. `session` can be an 8-character fragment; the uuid must be exact.
- `grep <phrase> [--scope project|all] [--limit N]`: content-search the raw logs when a lesson has no clean anchor.
- `stamp <name>... [--kind K --note "..." --dry]`: record the current session and latest message uuid as a source on one or more cairns.
- `verify <name> [--passed]`: show a cairn's claims and staleness; `--passed` bumps `verified` once you have confirmed it still holds.
- `vault [--out DIR] [--dry]`: render the cairns into `vault/` as markdown a notes app can browse and graph.

## The Cairn Format

TOML frontmatter between `+++` lines, then a markdown body. The standard library parses it, so there is no dependency.

- `name`: stable slug, equal to the filename, used in `related`.
- `description`: one line; drives recall ranking.
- `type`: `feedback` | `project` | `reference` | `user`.
- `tags`: array, for associative recall.
- `related`: array of other cairn names. This is the graph. A link to a cairn that does not exist yet is allowed and marks a cairn worth writing.
- `status`: `active` (grounded against the machine or affirmed by its owner) | `migrated` (came from another machine, not verified on this one) | `archive` (superseded or historical, kept as a record).
- `verified` / `verified_method`: when it was last grounded against reality, and how.
- `[[sources]]`: array of `{session, uuid, kind, note}`. Added by `cairn stamp`, never typed by hand.
- Body: the lesson **and the reason**. Session logs do not store reasoning, so the body is the only place it survives.

## The Vault

`cairn vault` is a one-way projection for reading. `cairns/` stays the source of truth; regenerating overwrites any edit made in `vault/`.

- One note per cairn at `<type>/<name>.md`, so the top-level folders are the four types.
- YAML frontmatter, a title, the description as a lead quote, the body untouched, then `## Related cairns` as real `[[links]]`, `## Verification` and `## Provenance`.
- `source: cairns/<name>.md` is the first frontmatter key and marks a note as rendered. Only marked notes are pruned on regeneration.
- A `[[x]]` in the description, verification method or a source note stays a link only when `x` is a cairn; everything else is escaped so it draws no phantom node.

## What Provenance Can And Cannot Do

It can reconstruct from a log: the user's words, the assistant's visible text, every tool call, every raw result and error. Backpointers are `{session file, message uuid}`.

It cannot recover private reasoning: thinking blocks store only a signature, never text. That is why the reason goes in the cairn body.

## Known Limits

- `grep` prefilters on the raw line and then matches rendered text, so a phrase whose JSON escaping splits it can be missed. Good for plain phrases.
- Logs can be large, and `source` and `grep` parse them live.
