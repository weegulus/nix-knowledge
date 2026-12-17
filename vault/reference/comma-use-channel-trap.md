---
source: cairns/comma-use-channel-trap.md
tags: [comma, nix-index, nixpkgs, NIX_PATH]
type: reference
status: migrated
verified: 2026-08-09
---

# comma-use-channel-trap

> comma silently ignores COMMA_NIXPKGS_FLAKE whenever NIX_PATH contains 'nixpkgs=', which is the default on NixOS. comma then resolves against the system's nixpkgs while nix-locate answers from an nixos-unstable database. That skew is why comma randomly cannot find things.

Measured 2026-08-09: comma's `src/main.rs` read via the GitHub API (nix-community/comma at master, last pushed 2026-06-26), with `NIX_PATH`, `nix registry list` and wrapper store paths observed live on NixOS. The mechanism is still true of upstream comma and is what to check when "comma cannot find a package that obviously exists".

**comma has a branch that throws away `COMMA_NIXPKGS_FLAKE` entirely, and a NixOS system with a channel-style `NIX_PATH` takes it.**

`src/main.rs`:

```rust
let use_channel = env::var("NIX_PATH").unwrap_or_default().contains("nixpkgs=");
...
if use_channel {
    run_cmd.args(["-f", "<nixpkgs>", choice]);   // nixpkgs_flake IGNORED
} else {
    run_cmd.args([format!("{nixpkgs_flake}#{choice}")]);
}
```

It is a substring test on `NIX_PATH`, nothing more. A NixOS system's `NIX_PATH` looks like:

```
NIX_PATH=nixpkgs=flake:nixpkgs:/nix/var/nix/profiles/per-user/root/channels
```

This contains `nixpkgs=`, so `use_channel` is **true**, permanently, for every invocation.

## Two consequences, and the second is the load-bearing one

**1. The database and the resolver are different trees.** `nix-locate` answers from a database built against **nixpkgs-unstable** (see [[nix-index-db-provenance]]). comma then builds against `<nixpkgs>`, which `NIX_PATH` points at `flake:nixpkgs`, then the registry, then the system's own nixpkgs pin. That is typically a different branch on a different day. Any attr the database knows that the pinned tree renamed or dropped comes back "no attribute", and the user falls back to `nix run`. That is the visible failure.

**2. `-F` / `COMMA_NIXPKGS_FLAKE` is a no-op while `NIX_PATH` has `nixpkgs=` in it.** The cheapest way to redirect comma, "just point it at a different flake", cannot work. The options are to unset `NIX_PATH` (which touches the whole system's `<nixpkgs>` resolution, a blast radius well beyond comma) or to not use comma as the driver at all.

## Other pieces of comma worth knowing

- Resolution is one subprocess: `nix-locate --minimal --at-root --whole-name /bin/<command>`. That is the ENTIRE name-to-attr mechanism.
- `choice` comes back as `attr.output`, for example `ripgrep.out`, `jq.bin`, `ffmpeg_7.bin`. The last dot-component is the nix OUTPUT, not part of the attr path. Split on the last dot.
- With the nix-index-database flake, `,` is a wrapper (`comma-with-db-2.4.1`) with `NIX_INDEX_DATABASE` `--set` to the **small** db, while `nix-locate` is a separate wrapper `--set` to the **full** db. Since comma spawns the `nix-locate` found on PATH, and that wrapper `--set`s unconditionally, the full db wins for actual lookups. comma's own small-db env only feeds its staleness check, which is skipped anyway because `src/index.rs` returns early when the db file is readonly (a store path always is).
- Small vs full is NOT fewer packages. Six commands tested against both dbs directly gave byte-identical attr lists. Small is built with `--filter-prefix '/bin/'`, i.e. fewer indexed FILE PATHS: 1.7 MB vs 97 MB.
- comma caches the picked attr in a per-user `choices` file under its state directory **forever**, with no invalidation, so a stale pick is an unbounded staleness source. Escape hatches are `, -d <cmd>` and `, -e`.

## The red herring

A per-user `files` file in the nix-index cache directory can look exactly like a rotten database, but **nothing reads it** when both binaries are wrappers with `NIX_INDEX_DATABASE` pointed into the store. It is not the cause of lookup failures. Check `strings <wrapper> | grep NIX_INDEX` before believing any nix-index staleness theory.

## Related cairns

- [[nix-index-db-provenance]]
