---
source: cairns/nix-index-db-provenance.md
tags: [nix-index, nix-index-database, comma, nixpkgs, channels]
type: reference
status: migrated
verified: 2026-08-09
---

# nix-index-db-provenance

> The nix-index-database release db is built from an unpinned nixpkgs-unstable tarball via NIX_PATH, not from its own flake.lock, so the tree it indexed is recorded nowhere. The flake.lock rev (nixos-unstable) is a usable proxy and matched a nixpkgs-multiverse revision in 9 of 12 releases.

Measurement basis (2026-08-09): `.github/workflows/update.yml`, `generated.nix`, `default.nix` and `nixos-module.nix` of nix-index-database were read through `gh api`; `nix-index` `src/bin/nix-index.rs:147` was read for the `-f` default; and the `flake.lock` of 12 releases was walked and intersected against the `revisions.json` of nixpkgs-multiverse.

**The db is not built from the flake. There are two different nixpkgs trees inside nix-index-database and only one of them is recorded.**

`flake.nix` pins `inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable"`. That is the tree the *flake* builds and checks against.

The db build ignores it. `.github/workflows/update.yml`:

```yaml
- uses: cachix/install-nix-action@v31
  with:
    nix_path: nixpkgs=https://github.com/NixOS/nixpkgs/archive/nixpkgs-unstable.tar.gz
...
- run: nix run github:nix-community/nix-index#nix-index -- --db ./${{ matrix.system }}-index --system ${{matrix.system}}
```

There is no `-f`, and `nix-index/src/bin/nix-index.rs:147` is `#[clap(short = 'f', long, default_value = "<nixpkgs>")]`. So the db indexes `<nixpkgs>` = **nixpkgs-unstable, as a branch tarball, at whatever moment the cron runner started.** That rev is written down nowhere: `generated.nix` carries only a url and per-system hashes, and the release tag is a bare timestamp (`2026-08-02-054338`).

**This matters because nixpkgs-unstable != nixos-unstable.** They are different branches. [[nixpkgs-multiverse]] only indexes nixos-unstable (1374 bumps + 22 releases, from the `nixos/unstable/` S3 prefix), so an *exact* db-tree -> multiverse-revision match is structurally impossible, not merely inconvenient.

## The flake.lock rev is a good proxy

The last 12 `update generated.nix` commits were walked and each one's `flake.lock` nixpkgs rev was looked up in multiverse's `revisions.json`:

| release | lock rev | in multiverse |
|---|---|---|
| 2026-08-09 | f13ff45afd1b | no |
| 2026-08-02 | 148bab9c1c3c | no |
| 2026-07-26 | e2587caef70c | no |
| 2026-07-19 | 61b7c44c4073 | yes (2026-07-18) |
| 2026-07-12 | e7a3ca8092b6 | yes (2026-07-11) |
| 2026-07-05 | 65179426c83b | yes (2026-07-02) |

The six older releases of the 12 also hit, so 9 of 12 matched exactly.

The three misses are **not** the channel problem. Multiverse's index tip is 2026-07-19 and it holds nothing after that, so once the index refreshes that column goes 12/12. Pairing the db with its own `flake.lock` rev therefore yields a real multiverse revision, reliably.

Residual error: the lock rev's commit date runs **1-8 days behind** the release date, and the db's actual tree is nixpkgs-unstable at release time, which is *ahead* of nixos-unstable. So the proxy is a few days stale relative to the real thing.

**That residual barely matters.** The db is only ever used for one hop: command name -> attr name. That mapping only breaks on an attr *rename*, not on version drift. So pairing the db with its lock rev is a sane default, not a correctness requirement; misses fall back to a plain `nix run`.

## The freshness axis is the wrong axis

The db is a read-only index. It never builds or installs anything; comma and similar tools build from whatever nixpkgs revision they resolve, not from the db. A stale db can only make a lookup miss; it cannot break a system.

What bites is **skew** between the db and the nixpkgs tree you build from. A db newer than that tree -> misses. A db older -> misses. Either direction. Updating the db alone makes skew WORSE, because the tree you build from does not move with it. With multiverse in the loop a fresh db is unnecessary: pin the nixpkgs revision you build from to the db's paired tree and a six-month-old db works fine, because every path from an old revision still substitutes (verified, see [[nixpkgs-multiverse]]).

## Module mechanics

`nixos-module.nix` sets `programs.nix-index.package = lib.mkDefault packages.nix-index-with-db` (full db) and, when `comma.enable`, adds `packages.comma-with-db`. `default.nix` **hardcodes** comma to `nix-index-small-database`. That is not a module option, so changing it means overriding the package. See [[comma-use-channel-trap]] for why that turns out not to matter.

Release cadence: cron `51 2 * * 0`, i.e. weekly on Sunday.

## Related cairns

- [[nix-shop]]
- [[comma-use-channel-trap]]
- [[nixpkgs-multiverse]]
