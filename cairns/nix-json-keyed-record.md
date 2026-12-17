+++
name = "nix-json-keyed-record"
description = "nix `--json` (path-info and likely others) now outputs a record keyed by store path (json-format 1, the current default) and warns that the default will change. Pin `--json-format 1`, and in nushell parse with `values | get X`, not `get X`."
type = "reference"
tags = ["nix", "nushell", "json", "path-info", "closure", "gotcha"]
related = []
status = "migrated"
verified = 2026-07-23
+++

Measurement basis (2026-07-23): `nix path-info --recursive --json` and `--json-format 1` and `2` were run live on a nixos-unstable (26.11) system, confirming the shapes, the deprecation warning, and the `values | get narSize | math sum` fix.

`nix ... --json` (hit on `nix path-info`, likely the same for other subcommands) now emits a JSON **object keyed by full store path**, not the old flat array of records:

```json
{"/nix/store/<hash>-<name>": {"ca": null, "narSize": 520456, "references": [...], ...}, ...}
```

It also prints a stderr deprecation: `'--json' without '--json-format' is deprecated; please specify '--json-format 1' or '--json-format 2'`. The **current default is format 1** (the store-path-keyed object above). **Format 2** wraps it: `{"info": {"<hash>-<name>": {...}}, ...}` (the key is hash-name, with no `/nix/store/` prefix). Note `--json-format N` alone (without `--json`) is NOT json; it still needs `--json`.

## The nushell fix

Old code `... | from json | get narSize | math sum` worked when the top level was a LIST of records (`get` pulled the column). On the keyed object it returns nothing, so a sum over it comes out as 0. Fix: pull the inner records with `values` first, and pin the format to silence the warning and lock the shape:

```nu
^nix path-info --recursive --json --json-format 1 /nix/var/nix/profiles/system
| from json | values | get narSize | math sum
```

`values` turns the `{path: {...}}` record into a list of the inner `{...}` records; `get narSize` then works as a column pull again.

## Gotcha within the gotcha

`nu -c 'from json | ...'` does NOT receive externally piped stdin (a `Pipeline empty` error). That is a `nu -c` limitation, not a logic bug. For scratch verification from another shell, sum with jq instead: `nix path-info --recursive --json ... | jq '[.[].narSize] | add'`. Inside an actual nushell script the pipe is in-process, so `values | get narSize` is fine there.
