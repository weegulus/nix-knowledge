---
source: cairns/shop-index-generation.md
tags: [nix-shop, shop, restock, nixpkgs, index, s3, nix-releases]
type: reference
status: migrated
verified: 2026-10-21
---

> How nix-shop generates its own nixpkgs revision index instead of fetching nixpkgs-multiverse's: the two stages, the bare-clone requirement, the offset invariant, measured costs and growth.

# nix-shop index generation

nix-shop stopped fetching nixpkgs-multiverse's two JSON files (multiverse is by Farid Zakaria, fzakaria) and generates its own index, anchored at the nixpkgs revision the user pins. Tool overview: [[nix-shop]]; how to run the refresh command correctly: [[restock-repo-trap]]. Measurements below were taken on nix 2.34.8.

The files, all at the nix-shop repo root:

- `tools/revisions.nu` is stage 1, the revision list (nushell).
- `tools/index.py` is stage 2, the version index (python).
- `tools/extract-versions.nix` is the vendored extractor.
- `tools/restock.nu` is the refresh command, run after the pin moves.
- `index/revisions.json` and `index/versions.json` are generated and committed.
- `index/paired-rev` records the nix-index db rev this index is paired with.
- `index/.per-rev/` is the extraction cache, gitignored, about 50 MB.

The language split is deliberate. Stage 2 is about 1404 subprocess orchestrations plus a 25M-insertion merge, so it is Python. `restock` and stage 1 are thin interactive orchestration, so they are nushell.

## Stage 1: where revisions come from

The `nix-releases` S3 bucket, `nixos/unstable/` prefix. This is NixOS release infrastructure, not multiverse's, so using it is not a dependency on that project. A directory appears there only once Hydra published the channel, which is exactly what makes those store paths substitutable. The commit is embedded in the directory name (`nixos-26.11pre1048607.b7c2ada94fe9`), so the whole list is a few paginated listings.

Release points are a separate source: git tags in the clone, not the bucket. The bucket's first entry under `nixos/25.05/` is already a backport bump past the release. Multiverse's release revisions are the tag object SHAs; this index uses the commit each tag peels to, which is what `rev` means to `fetchTree`.

Stage 1 is cheap: the whole listing plus every git resolution takes about 4 seconds (`par-each --threads 16`). The bucket, commit and revision counts it prints drift on every restock, so they are read off the run, not recorded.

A pile of the oldest bucket entries carry no commit hash at all (pre-2013 names like `nixos-0.1pre26901`). They are permanently unindexable, which is an upstream limit.

## Stage 2: the expensive half

Per revision: `git archive` out of the bare clone into a scratch dir, `nix hash path --sri` for the narHash, and one `nix-instantiate --eval --strict` over the attribute list. The checkout never enters the nix store; multiverse's author measured the store-materialising alternative at about 519 GB for the full set.

The bare clone is mandatory. A bare nixpkgs clone is about 3.3 GB. `index.py` has no `nix flake prefetch` fallback (multiverse's does), so no clone means no index. zstd-6 gains nothing on it: a real 91.4 MiB packfile compressed 1.009x, because packfiles are already zlib-compressed.

## The attribute trim (tried and reverted)

An early design fed `extract-versions.nix` only the attributes that `nix-locate` says ship an executable. It was reverted: `nix-locate` cannot see unfree packages, so the trim amputated the whole unfree class from the version axis (rpcs3, discord, steam, vscode, obsidian, spotify). The error is treating "the database says it has no `/bin/`" as "it has no `/bin/`". The shipped index extracts every top-level attribute. The reasoning for the trim was that shop resolves command -> attribute -> version, so an attribute with no `/bin/` entry can never be reached:

```
attrs shipping /bin/<something>       26,184
of which top-level                    18,145
mv index attrs shipping NO binary     12,901   <- 42% of theirs, dead weight for shop
per-revision extract, all attrs       8.2s  24,827 attrs  552K
per-revision extract, binary only     5.5s  18,093 attrs  388K
```

## Measured results

A full build indexed 1401 of 1404 revisions in about 27 minutes at 12 threads. The 3 failures are the 2015/2016 release tags, which do not evaluate on nix 2.34.8. The trimmed variant (18,110 attrs, 185,892 pairs, 2.86 MB) was never shipped; multiverse's own index is 30,947 attrs, 289,521 pairs, 5.18 MB. The full-attribute index beats it on both attributes and pairs, which the trimmed version did not.

Sizes drift with every restock, so treat these as an order of magnitude: about 31,000 attributes, about 300,000 (attribute, version) pairs, a `versions.json` of about 4.7 MB, and about 1,400 revisions from 2015-09-30 onward. After a restock the `paired-rev` must be present in `revisions.json`, which is what makes the pairing exact.

### What a `versions.json` entry means

Read from the loop in `tools/index.py`: revisions are walked in ascending offset order and `attrs[attr][version] = off` overwrites, so each (attribute, version) points at the LAST indexed revision that shipped that exact version string. Confirmed on data: every attribute with a single version (`wmctrl`, `libtatsu`, `rt5677-firmware`) pointed at the tip. For consequences when a version is used as a pin, see [[nix-shop-dependency-shim]] and [[version-attr-is-not-the-rev]].

### Exact pairing

`shop --rev` reports `exact pairing with the nix-index database` instead of "nearest indexed revision" because the database's `flake.lock` revision (`148bab9c1c3c` at the time) is in the index: it indexes forward to the user's own pin. The skew that made comma unreliable is structurally gone, see [[comma-use-channel-trap]] and [[nix-index-db-provenance]].

narHash sanity was independently confirmed: `git archive` plus `nix hash path` reproduced `sha256-IItrdb7Puk05RqOBWZYFC5X6Wl1sJmCfh5MWVHw5iMM=` for `b7c2ada94fe9`, byte-matching a flake lock entry, and the same for `148bab9c1c3c` against nix-index-database's `flake.lock`.

## restock

```
restock [--repo .] [--clone <bare>] [--pin <rev|channel>] [--input nixpkgs] [--threads 12] [--rebuild]
```

Pin resolution, first hit wins, and it prints which source it used:

1. `--pin <40-hex>` or `--pin nixos-unstable` (fetches `https://channels.nixos.org/<channel>/git-revision`)
2. `flake.lock` -- via `root -> inputs -> node`, so `follows` chains resolve
3. a pins lockfile in the repo, if one exists
4. `<nixpkgs>/.git-revision` -- channel tarballs carry this; a github `fetchTree` checkout does NOT

Step 2 beating step 3 is a trap, and `--repo` defaults to `.`: a bare restock from the nix-shop root resolves nix-shop's own `flake.lock` and silently appends nothing. See [[restock-repo-trap]].

Measured on nix 2.34.8, 2026-08-20: a no-op takes 6.3 s and an incremental add 14.8 s (one new revision: appended, indexed, merged), against about 27 minutes for a full rebuild. Eight revisions at once took 0.4 minutes of extraction, 8/8, zero failures; the bare-clone `git fetch` dominates the wall clock, not the indexing.

## The offset invariant

`versions.json` stores bare offsets into `revisions.json`. A restock that inserted a revision anywhere but the end would silently repoint every offset past it, and `revisionCount` would NOT catch it because the count still matches. So `revisions.nu --merge` keeps every existing entry exactly where it is and appends only revisions newer than the current tail; anything else is skipped loudly with a pointer to `--rebuild`.

This matters beyond offsets: the engine's `at "<date>"` walks the array assuming date order, and `tip` is just the last element.

How often it would fire: once in 1383 bumps. Publication order against commit date has exactly one inversion: `64c08a7ca051` (2026-05-23) was published before `2fad6eac6077` (2025-11-27).

## Index size and growth

`versions.json` has to be a tracked file, because the module reads it as a path literal, and at several MB it is larger than the default new-file size limit of some tooling, so it can silently go missing for anyone cloning if it is not actually committed.

Growth is easy to misjudge from a small sample. Measured on 2026-08-20 over a real 8-revision restock: bytes per (attribute, version) pair held at about 15.7, but pairs per revision was 331 where a one-revision sample had suggested 141, so bytes per revision was about 5.07 KiB rather than about 2.1 KiB. The per-pair constant is stable; the per-revision figure is whatever the day's nixpkgs bump happened to touch, so one revision is a data point, never a rate.

Compact JSON separators (`separators=(",", ":")`) bought 12%: 3,252,471 to 2,862,575 bytes, free, since the engine parses with `fromJSON` and never sees whitespace.

## Repository

- https://github.com/weegs710/nix-shop

## Related cairns

- [[nix-shop]]
- [[restock-repo-trap]]
- [[nixpkgs-multiverse]]
- [[nix-index-db-provenance]]
- [[nix-shop-dependency-shim]]
- [[version-attr-is-not-the-rev]]
- [[comma-use-channel-trap]]
