#!/usr/bin/env python3
"""cairn -- provenance-tracked knowledgebase over the session logs.

subcommands: source, grep, recall, index, stamp, verify, vault (run `cairn <cmd> -h`).
"""

import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

import tomllib

ROOT = Path(os.environ.get("CAIRN_ROOT") or Path(__file__).resolve().parent.parent)
CAIRN_DIR = ROOT / "cairns"
PROJECTS = Path(os.environ.get("CAIRN_LOGS") or Path.home() / ".claude/projects")
# Claude Code names a project's log dir after its path; only the "/" -> "-" form is confirmed, so CAIRN_SLUG overrides it
SLUG = os.environ.get("CAIRN_SLUG") or re.sub(r"[^A-Za-z0-9-]", "-", str(ROOT))
INDEX = ROOT / "index/cairn-index.json"


def today():
    return datetime.date.today().isoformat()


def parse_text(text):
    # cairns = TOML frontmatter (+++ delimited) + md body; tomllib, no yaml dep
    if not text.startswith("+++"):
        raise ValueError("no +++ frontmatter")
    _, fm, body = text.split("+++", 2)
    return tomllib.loads(fm), body.strip()


def parse_cairn(path):
    return parse_text(path.read_text())


def read_cairns():
    # bytes read once, so the fingerprint and the parse always describe the same snapshot
    raw = {}
    for p in sorted(CAIRN_DIR.glob("*.md")):
        try:
            raw[p.name] = p.read_bytes()
        except OSError:
            continue
    return raw


def fingerprint_of(raw):
    # content, not mtime: an edit, add, delete or rename changes it, a touch with identical bytes does not
    h = hashlib.sha256()
    for name, data in raw.items():
        h.update(name.encode() + b"\0" + data + b"\0")
    return h.hexdigest()


def build_index(raw):
    entries, names, skipped = [], set(), []
    for name, data in raw.items():
        try:
            # same newline handling as Path.read_text, so a rebuilt index matches the old one
            text = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
            meta, body = parse_text(text)
        except Exception as e:
            skipped.append((name, e))
            continue
        meta["file"] = name
        meta["body"] = body
        entries.append(meta)
        names.add(meta.get("name"))
    dangling = [(e["name"], r) for e in entries for r in e.get("related", []) if r not in names]
    doc = {"generated": today(), "count": len(entries), "fingerprint": fingerprint_of(raw), "cairns": entries}
    return json.dumps(doc, indent=2, default=str), dangling, skipped


def write_index(text):
    # temp file plus rename, so a recall reading while another rebuilds never sees half an index
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    tmp = INDEX.with_name(f".{INDEX.name}.{os.getpid()}.tmp")
    try:
        tmp.write_text(text)
        os.replace(tmp, INDEX)
    finally:
        tmp.unlink(missing_ok=True)


def iter_logs(scope="project"):
    # 'project' = this project's logs incl subagents; 'all' = every slug
    root = PROJECTS if scope == "all" else PROJECTS / SLUG
    return sorted(root.glob("**/*.jsonl"))


def resolve_log(session):
    # session may be a bare id/filename/fragment; logs span many slugs + subagents
    session = session.replace(".jsonl", "")
    hits = list(PROJECTS.glob(f"**/{session}.jsonl")) or list(
        PROJECTS.glob(f"**/*{session}*.jsonl")
    )
    return hits[0] if hits else None


def load_threads(path):
    # one pass: index by uuid + build the child map so context walks are O(1)
    by_uuid, children = {}, {}
    with path.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                o = json.loads(line)
            except Exception:
                continue
            u = o.get("uuid")
            if not u:
                continue
            by_uuid[u] = o
            children.setdefault(o.get("parentUuid"), []).append(u)
    return by_uuid, children


def message_text(o):
    # full untruncated text of a message -- search + slicing need everything
    msg = o.get("message") or {}
    c = msg.get("content")
    parts = []
    if isinstance(c, str):
        parts.append(c)
    elif isinstance(c, list):
        for b in c:
            if not isinstance(b, dict):
                parts.append(str(b))
                continue
            t = b.get("type")
            if t == "text":
                parts.append(b.get("text", ""))
            elif t == "thinking":
                # harness stores only a signature, never the text -- skip empty noise
                txt = b.get("thinking", "").strip()
                if txt:
                    parts.append("[thinking] " + txt)
            elif t == "tool_use":
                parts.append(
                    f"[tool_use {b.get('name')}] " + json.dumps(b.get("input", {}))
                )
            elif t == "tool_result":
                rc = b.get("content")
                parts.append(
                    "[tool_result] " + (rc if isinstance(rc, str) else json.dumps(rc))
                )
            else:
                parts.append(f"[{t}]")
    return "\n".join(p for p in parts if p).strip()


def render(o, cap=600):
    text = message_text(o)
    return text[:cap] + (f"... (+{len(text) - cap} chars)" if len(text) > cap else "")


def cmd_source(args):
    path = resolve_log(args.session)
    if not path:
        sys.exit(f"no log found for session {args.session!r} under {PROJECTS}")
    by_uuid, children = load_threads(path)
    if args.uuid not in by_uuid:
        sys.exit(f"{args.uuid} not in {path.name} -- try `cairn grep`")

    # walk parentUuid up for what led here, then first child down for aftermath
    up, u = [], args.uuid
    while u and len(up) <= args.up:
        o = by_uuid.get(u)
        if not o:
            break
        up.append(u)
        u = o.get("parentUuid")
    order = list(reversed(up))
    d = args.uuid
    for _ in range(args.down):
        kids = children.get(d) or []
        if not kids:
            break
        d = kids[0]
        order.append(d)

    print(f"# {path.name}")
    print(f"# anchor {args.uuid}  ({len(up) - 1} up / {len(order) - len(up)} down)\n")
    for u in order:
        o = by_uuid[u]
        role = (o.get("message") or {}).get("role") or o.get("type")
        agent = f" [subagent {o.get('agentName')}]" if o.get("isSidechain") else ""
        mark = "   <<< ANCHOR" if u == args.uuid else ""
        print(f"--- {o.get('timestamp', '?')}  {role}{agent}{mark}")
        print(render(o))
        print()


def cmd_grep(args):
    # content-search raw logs -- fallback anchor finder when no clean origin
    needle = args.phrase.lower()
    hits = 0
    for lg in iter_logs(args.scope):
        try:
            with lg.open() as f:
                for line in f:
                    if needle not in line.lower():  # cheap prefilter before parse
                        continue
                    try:
                        o = json.loads(line)
                    except Exception:
                        continue
                    if o.get("type") not in ("user", "assistant"):
                        continue
                    txt = message_text(o)
                    idx = txt.lower().find(needle)
                    if idx < 0:
                        continue
                    snip = txt[max(0, idx - 55) : idx + 85].replace("\n", " ")
                    ts = (o.get("timestamp") or "?")[:19]
                    role = (o.get("message") or {}).get("role")
                    print(f"{lg.stem[:8]}  {o.get('uuid')}  {ts}  {role}")
                    print(f"    ...{snip}...")
                    hits += 1
                    if hits >= args.limit:
                        print(f"\n({hits} hits, capped)")
                        return
        except Exception:
            continue
    print(f"\n({hits} hits)")


def cmd_index(args):
    # parse every cairn into one json recall reads -- no per-query md parse
    text, dangling, skipped = build_index(read_cairns())
    for name, e in skipped:
        print(f"  SKIP {name}: {e}")
    write_index(text)
    print(f"indexed {json.loads(text)['count']} cairns -> {INDEX}")
    for a, b in dangling:
        print(f"  dangling related (future cairn, ok): {a} -> {b}")
    refresh_vault()


BODY_HIT_CAP = 8


def load_index():
    # recall must never answer from an index older than the cairns, so a missing, unreadable or mismatched one is rebuilt here
    raw = read_cairns()
    fp = fingerprint_of(raw)
    try:
        idx, why = json.loads(INDEX.read_text()), "stale"
    except FileNotFoundError:
        idx, why = None, "missing"
    except (OSError, ValueError):
        idx, why = None, "unreadable"
    if not isinstance(idx, dict):
        idx, why = None, "unreadable"
    if idx is not None and idx.get("fingerprint") == fp:
        return idx
    text, _, skipped = build_index(raw)
    for name, e in skipped:
        print(f"  SKIP {name}: {e}", file=sys.stderr)
    try:
        write_index(text)
        print(f"(index was {why} -- rebuilt)", file=sys.stderr)
    except OSError as e:
        print(f"(index was {why} and could not be rewritten: {e} -- answering from a fresh in-memory copy)", file=sys.stderr)
    return json.loads(text)


def cmd_recall(args):
    idx = load_index()
    terms = [t for t in re.split(r"\W+", args.query.lower()) if t]
    # anchored at word start so "io" stops matching inside "version"/"action",
    # open at the end so "secret" still reaches "secrets"
    pats = [re.compile(r"\b" + re.escape(t)) for t in terms]
    scored = []
    for c in idx["cairns"]:
        name_tags = (c.get("name", "") + " " + " ".join(c.get("tags", []))).lower()
        desc = c.get("description", "").lower()
        body = c.get("body", "").lower()
        s, covered = 0, 0
        for pat in pats:
            n, d, b = (
                len(pat.findall(name_tags)),
                len(pat.findall(desc)),
                len(pat.findall(body)),
            )
            if n or d or b:
                covered += 1
            # body capped so a long cairn cannot outrank a precise one on bulk alone
            s += 5 * n + 2 * d + min(b, BODY_HIT_CAP)
        # a cairn matching every term beats one matching a single term repeatedly
        s = int(s * (covered / len(pats)))
        if s:
            scored.append((s, c))
    if not scored:
        print(f"no cairns match {args.query!r} -- try `cairn grep` on the raw logs")
        return
    scored.sort(key=lambda x: -x[0])
    # generated reference cairns (a *-generated tag) rank in their own block, so they never push a lesson out of the top N
    gen = lambda c: any(str(t).endswith("-generated") for t in c.get("tags", []))
    ref = [x for x in scored if gen(x[1])]
    shown = [x for x in scored if not gen(x[1])][: args.limit]
    if ref:
        shown += [(None, None)] + ref[: args.limit]
    for s, c in shown:
        if c is None:
            print(f"\n--- reference ({len(ref)} generated matches, top {min(len(ref), args.limit)}) ---")
            continue
        head = f"{c.get('type')}, {c.get('status')}, verified {c.get('verified')}"
        print(f"\n[{s}] {c['name']}  ({head})")
        print(f"    {c.get('description')}")
        srcs = c.get("sources", [])
        for src in srcs:
            if src.get("session") and src.get("uuid"):
                sess = src["session"][:8]
                print(f"    source -> cairn source {sess} {src['uuid']}")
            else:
                print(f"    source -> ({src.get('kind', 'origin')}: {src.get('note', '')})")
        if not srcs:
            print("    source -> (none, imported from another machine)" if c.get("status") == "migrated" else "    source -> (none, pre-Cairn)")
        if c.get("related"):
            print(f"    related: {', '.join(c['related'])}")


def current_session():
    # live session = newest-mtime log in this slug (actively appended)
    logs = sorted((PROJECTS / SLUG).glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    return logs[-1] if logs else None


def last_anchor(path):
    # default anchor = the most recent real message uuid in the session
    last = None
    with path.open() as f:
        for line in f:
            if '"uuid"' not in line:
                continue
            try:
                o = json.loads(line)
            except Exception:
                continue
            if o.get("type") in ("user", "assistant") and o.get("uuid"):
                last = (o["uuid"], o.get("timestamp"))
    return last


def cmd_stamp(args):
    # capture session+uuid so provenance is never lost (see thinking-not-persisted)
    path = resolve_log(args.session) if args.session else current_session()
    if not path:
        sys.exit("no session log found to stamp")
    uuid, ts = (args.uuid, None)
    if not uuid:
        got = last_anchor(path)
        if not got:
            sys.exit("no anchor uuid in session")
        uuid, ts = got
    block = (
        f'\n[[sources]]\nsession = "{path.stem}"\nuuid = "{uuid}"\n'
        f'kind = "{args.kind}"\nnote = "{args.note}"\n'
    )
    print(f"# provenance for right now (session {path.stem[:8]}, {ts or '?'}):")
    print(block)
    if not args.dry:
        # every name is checked before any is written, so a typo in a batch stamps nothing
        files = []
        # callers that build the Namespace themselves still pass one name as a plain string
        for name in [args.name] if isinstance(args.name, str) else args.name:
            cf = CAIRN_DIR / f"{name}.md"
            if not cf.exists():
                sys.exit(f"no cairn {name!r} -- use --dry to just print the block (nothing was stamped)")
            if "sources = []" in cf.read_text():
                sys.exit(f"{name} has `sources = []` -- delete that line first (nothing was stamped)")
            files.append(cf)
        for cf in files:
            parts = cf.read_text().split("+++")
            parts[1] = parts[1].rstrip() + "\n" + block
            cf.write_text("+++".join(parts))
            print(f"-> appended to {cf.name}")
        refresh_vault()


def cmd_verify(args):
    cf = CAIRN_DIR / f"{args.name}.md"
    if not cf.exists():
        sys.exit(f"no cairn {args.name!r}")
    meta, body = parse_cairn(cf)
    v = meta.get("verified")
    age = (datetime.date.today() - v).days if isinstance(v, datetime.date) else "?"
    print(f"{meta['name']}  --  last verified {v} ({age} days ago)")
    print(f"method: {meta.get('verified_method')}")
    print(f"\nre-ground these claims against the real box NOW:\n{body[:500]}")
    if args.passed:
        text = re.sub(
            r"verified = \d{4}-\d{2}-\d{2}",
            f"verified = {today()}",
            cf.read_text(),
            count=1,
        )
        cf.write_text(text)
        print(f"\n-> verified bumped to {today()}")
        refresh_vault()
    else:
        print("\n(run with --passed once you've confirmed it still holds)")


def local_config():
    # a per-box cairn.toml next to cairns/ names the vault; a repo without one renders into <root>/vault
    try:
        return tomllib.loads((ROOT / "cairn.toml").read_text())
    except FileNotFoundError:
        return {}


VAULT = Path(local_config().get("vault", ROOT / "vault")).expanduser()
VAULT_BARE = re.compile(r"^[A-Za-z0-9_./-]+$")


def yaml_scalar(v):
    s = str(v)
    return s if VAULT_BARE.match(s) else json.dumps(s, ensure_ascii=False)


def literal_links(text, names):
    # a [[x]] in metadata stays a link only when x is a cairn, so TOML table names and placeholders add no phantom notes
    def fix(m):
        return m.group(0) if m.group(2) and m.group(1).strip() in names else "\\[\\[" + m.group(0)[2:]

    return re.sub(r"\[\[([^\]|\n]*)(?:\|[^\]\n]*)?(\]\])?", fix, text)


def render_note(meta, body, names):
    # notes apps read YAML frontmatter and [[links]], not +++ TOML or a related array
    name = meta["name"]
    fm = ["---", f"source: cairns/{name}.md"]
    tags = [re.sub(r"\s+", "-", t.strip()) for t in meta.get("tags", [])]
    if tags:
        fm.append("tags: [" + ", ".join(yaml_scalar(t) for t in tags) + "]")
    for key in ("type", "status", "verified"):
        if key in meta:
            fm.append(f"{key}: {yaml_scalar(meta[key])}")
    fm.append("---")
    out = ["\n".join(fm), ""]
    if not re.match(r"#\s", body):
        out += [f"# {name}", ""]
    if meta.get("description"):
        out += ["> " + literal_links(" ".join(meta["description"].split()), names), ""]
    out += [body, ""]
    if meta.get("related"):
        out += ["## Related cairns", ""] + [f"- [[{r}]]" for r in meta["related"]] + [""]
    if meta.get("verified_method"):
        method = literal_links(meta["verified_method"], names)
        out += ["## Verification", "", f"{meta.get('verified', '')} -- {method}", ""]
    if meta.get("sources"):
        out += ["## Provenance", ""]
        for s in meta["sources"]:
            kind = f" ({s['kind']})" if s.get("kind") else ""
            if s.get("session") and s.get("uuid"):
                line = f"- `cairn source {s['session'][:8]} {s['uuid']}`{kind}"
            else:
                line = f"- {s.get('kind', 'origin')}"
            if s.get("note"):
                line += ": " + literal_links(" ".join(s["note"].split()), names)
            out.append(line)
        out.append("")
    return "\n".join(out)


def vault_notes():
    parsed = []
    for p in sorted(CAIRN_DIR.glob("*.md")):
        try:
            parsed.append(parse_cairn(p))
        except Exception:
            continue
    names = {meta["name"] for meta, _ in parsed}
    return {
        Path(meta.get("type", "unsorted")) / f"{meta['name']}.md": render_note(meta, body, names)
        for meta, body in parsed
    }


def sync_vault(out, dry=False):
    # only rendered notes carry the source marker, so notes written by hand in the vault are never pruned
    want = vault_notes()
    written = 0
    for rel, text in want.items():
        dest = out / rel
        if dest.exists() and dest.read_text() == text:
            continue
        written += 1
        if not dry:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text)
    stale = []
    if out.is_dir():
        for f in sorted(out.rglob("*.md")):
            rel = f.relative_to(out)
            if rel in want or any(part.startswith(".") for part in rel.parts):
                continue
            if f.read_text().startswith("---\nsource: cairns/"):
                stale.append(rel)
    if not dry:
        for rel in stale:
            (out / rel).unlink()
    return written, len(want) - written, stale


def refresh_vault():
    # a vault that was never made stays absent, so a bare index run creates nothing outside the repo
    if not VAULT.is_dir():
        return
    try:
        written, same, stale = sync_vault(VAULT)
        print(f"vault: {written} written, {same} unchanged, {len(stale)} removed -> {VAULT}")
    except Exception as e:
        print(f"  vault sync skipped: {e}")


def cmd_vault(args):
    out = Path(args.out).expanduser() if args.out else VAULT
    written, same, stale = sync_vault(out, args.dry)
    print(f"{'would write' if args.dry else 'wrote'} {written}, {same} unchanged, {len(stale)} stale -> {out}")
    for rel in stale:
        print(f"  {'would remove' if args.dry else 'removed'} {rel}")


def main():
    p = argparse.ArgumentParser(prog="cairn", description=__doc__)
    sub = p.add_subparsers(required=True)
    s = sub.add_parser("source", help="slice the log moment a lesson came from")
    s.add_argument("session")
    s.add_argument("uuid")
    s.add_argument("--up", type=int, default=6)
    s.add_argument("--down", type=int, default=2)
    s.set_defaults(func=cmd_source)

    g = sub.add_parser("grep", help="content-search the raw logs for a phrase")
    g.add_argument("phrase")
    g.add_argument("--scope", choices=("project", "all"), default="project")
    g.add_argument("--limit", type=int, default=20)
    g.set_defaults(func=cmd_grep)

    ix = sub.add_parser("index", help="rebuild the json index from the cairns")
    ix.set_defaults(func=cmd_index)

    rc = sub.add_parser("recall", help="search the cairns (the cold entry point)")
    rc.add_argument("query")
    rc.add_argument("--limit", type=int, default=8)
    rc.set_defaults(func=cmd_recall)

    sp = sub.add_parser("stamp", help="capture session+uuid provenance into one or more cairns")
    sp.add_argument("name", nargs="+")
    sp.add_argument("--uuid")
    sp.add_argument("--session")
    sp.add_argument("--kind", default="discussion")
    sp.add_argument("--note", default="")
    sp.add_argument("--dry", action="store_true", help="print the block, don't write")
    sp.set_defaults(func=cmd_stamp)

    vf = sub.add_parser("verify", help="reground a cairn against reality + bump date")
    vf.add_argument("name")
    vf.add_argument("--passed", action="store_true")
    vf.set_defaults(func=cmd_verify)

    vt = sub.add_parser("vault", help="render the cairns into a notes vault (YAML + [[links]])")
    vt.add_argument("--out", help=f"vault directory (default {VAULT})")
    vt.add_argument("--dry", action="store_true", help="count and list, write nothing")
    vt.set_defaults(func=cmd_vault)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
