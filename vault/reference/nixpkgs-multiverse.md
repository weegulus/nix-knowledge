---
source: cairns/nixpkgs-multiverse.md
tags: [nixpkgs, multiverse, flakes, fetchTree, versions]
type: reference
status: migrated
verified: 2026-08-09
---

# nixpkgs-multiverse

> fzakaria/nixpkgs-multiverse: MIT, zero flake inputs, lazy fetchTree by narHash. What its index actually contains (30,947 top-level attrs only, 1396 nixos-unstable-era revisions), the verified numbers, and three gotchas: unfree throws, legacyPackages is not a package set, the index tip goes stale. Later upstream additions (fast mode, the pin solver, new counts) are appended at the bottom, UNMEASURED.

Measurement basis (2026-08-09): README, DESIGN, `flake.nix`, `multiverse.nix`, `extract-versions.nix` and `fetch-unstable-revisions.sh` were read through `gh api`. The real `index/versions.json` and `revisions.json` were downloaded and measured with jq, and `nix eval` plus `nix build --dry-run` were run live. Read at repo rev `c2b0a50710c6`, when the repo was about one day old.

**Every nixpkgs revision reachable from one evaluation.** MIT. `github:fzakaria/nixpkgs-multiverse`, announced in a blog post of 2026-08-09.

## The trick

`flake.nix` has `inputs = { }` **deliberately**. Flake inputs are fetched EAGERLY: fzakaria measured a flake with 3 unused nixpkgs inputs materialising all 3 (~378MB each). At 1396 revisions that is fatal. So revisions are fetched with `builtins.fetchTree` pinned by `narHash`, memoised per revision offset in a lazy `listToAttrs`, and only materialised when a derivation is actually forced. A secondary reason: nixpkgs had no `flake.nix` before 20.03, so old revisions literally cannot be flake inputs.

Two files do everything:
- `revisions.json`: an ordered array, oldest first, `{rev, date, channel, narHash, release?}`.
- `index/versions.json`: `{revisionCount, attrs = {attr = {version = <offset into revisions>}}}`. It stores only the **newest** revision shipping each version. Keeping every revision would grow with revision count (~103MB); newest-only is flat (~5.4MB) AND build-correct (most patched, most recently on hydra, most likely to still substitute).

`checkedIndex` throws if `index.revisionCount != length revisions`, because offsets are only valid against the array they were built from. Appending is safe, reordering is not.

## Measured, not quoted

Against the real files, 2026-08-09:

| measure | value |
|---|---|
| revisionCount | 1396 |
| channels | 1374 nixos-unstable + 22 release |
| date span | 2015-09-30 .. 2026-07-19 |
| attrs in index | 30,947 |
| attrs containing a dot | 0 (top-level only) |
| top-level attrs in the compared `<nixpkgs>` | 27,772 |
| in both | 26,460 (95.3% of the compared set) |
| compared set, no version axis | 1,312 |
| in multiverse, gone from the compared set | 4,487 |

The 1,312 misses are almost all non-derivations: `nushellPlugins`, `dartHooks`, `fetchdocker`, `gitUpdater`, `skawarePackages`, `elk7Version`. `tools/extract-versions.nix` correctly drops anything that is not `type == "derivation"` or has no parseable version. So real coverage for runnable things is above 95%.

Live timings: `versionsOf` 1.5s cold including the flake fetch, then sub-second. First revision materialisation ~17s.

## The three gotchas

**1. Top-level attrs only.** There are zero nested attrs in the index. `nix-locate` happily returns `python314Packages.yt-dlp.out`, `haskellPackages.pandoc-cli.out`, `azure-sdk-for-cpp.curl.bin`, and those have **no version axis at all**. Any consumer has to detect this and say so rather than fail weirdly. Of 32 common commands sampled, every one had a top-level candidate.

**2. Unfree throws through the default flake outputs.** The index was BUILT with `allowUnfree = true` (`extract-versions.nix`), so unfree attrs are in there, but `flake.nix` passes `config = { }`, so forcing e.g. `versions.discord."0.0.103"` hits the unfree assertion. Verified live. Use `lib.mkMultiverse { config.allowUnfree = true; }`. This alone means you cannot consume multiverse's stock outputs directly on an allowUnfree system.

**3. `legacyPackages.<system>` is NOT a package set.** It is the multiverse API (`at`, `tip`, `versions`, `latest`, `versionsOf`, `revOf`, `revs`, `releases`). So `mv#jq.bin` gives "attribute not found". Anything expecting `<flake>#<attr>` installable syntax needs a wrapper flake that re-exports a real package set. See [[nix-shop]] for a tool built on multiverse.

**4 (bonus). The index tip is already stale.** The newest revision is 2026-07-19 and nothing is after it. `tip` is named for the tip of the INDEX, not the channel, and drifts until someone re-runs `tools/build-index.sh`. The refresh cadence was unknown because the repo was days old.

## The thing that made this viable

Old revisions still substitute. `nix build --dry-run` for old versions:

```
jq 1.5         4 paths fetched, 6.3 MiB    0 built
ripgrep 0.4.0  2 paths fetched, 6.0 MiB    0 built
htop 2.0.2     3 paths fetched, 5.9 MiB    0 built
tree 1.7.0     2 paths fetched, 6.0 MiB    0 built
```

These are 2016-2018 era builds (glibc 2.25/2.26/2.27), and nothing compiles from source: cache.nixos.org still has them. This was the biggest risk to any consumer of the index, and it did not materialise. NOT tested pre-2017.

## Composition seam (why it stitches to nix-index)

`nix-locate` answers **command -> attr**. Multiverse answers **attr + version -> revision**. Neither can do the other's half: multiverse's index has no `/bin/` data whatsoever, so without a nix-index db you must already know the attr name. And `versions.<attr>.<ver>` is a derivation, so comma's `attr.output` shape (`jq.bin`) traverses straight through it. Verified live:

```
$ nix eval --raw '...#versions.jq."1.7.1".bin.outPath'
/nix/store/n9ch6ggimi6ri5vx62mqmzgrrkb3qfwg-jq-1.7.1-bin
```

That seam is what a version-pinned runner such as [[nix-shop]] is built on.

---

## UPSTREAM HAS MOVED (added 2026-09-01, NOT re-measured)

**Everything above this line was measured against the real repo on 2026-08-09. Everything below is distilled from four later blog posts read 2026-09-01 and is the AUTHOR'S claim only: no file was downloaded and no number re-counted. Treat as a lead. Full URLs in [[fzakaria-blog-index]].**

fzakaria's later numbers, for scale only: ~1,534 revisions, ~31,904 packages, ~305,492 distinct (attr, version) pairs, `versions.json` ~5.3MiB plus a new `history.json` ~7.5MiB. Compare to the 1,396 / 30,947 / 5.4MB measured on 2026-08-09. If a consumer depends on any of these, re-measure.

### Fast mode: zero-eval store paths (/2026/08/14)

The headline gap in the version above was: asking for python3 3.8.9 meant fetching and evaluating a ~378MB nixpkgs tree from 2021 just to learn the `outPath`. There is now a `fast` attribute that skips it entirely:

```
nix build 'github:fzakaria/nixpkgs-multiverse#fast.versions.python3."3.8.9".out'
```

The source of the data is that every channel bump published a `store-paths.xz` (or a pre-2017 `MANIFEST`) listing every path Hydra built. Join that against the version index and every historical version has a concrete address.

The mechanism is **tomberek's `mkFakeDerivation`** (from `fastpkgs`), and it is generally useful: `builtins.storePath` is impure, but you can hand-attach the same context with `builtins.appendContext p { ${p} = { path = true; }; }` and then wrap it in an attrset shaped like a derivation (`type = "derivation"`, `name`, `outputs`, `out`). The CLI is satisfied, evaluation stays **pure**, and it works for a path that is not in your store and not in this evaluation's closure. No `--impure`, no experimental features.

**Two footguns when wiring this into a consumer:**
- A fake derivation has **no `drvPath`**: nothing can build it, it can only be substituted. The CLI often wants a drvPath, so you must append the output: `#fast.latest.hello.out`, `#fast.latest.ffmpeg.lib`.
- `meta` is empty and `override`/`nix develop` need a real derivation. Every fake carries a lazy `.eval` that is the real revision-exact derivation for those cases.

It rests entirely on cache.nixos.org still serving old paths; see the census in [[fzakaria-nix-binary-cache]].

### The pin solver: fewest nixpkgs (/2026/08/17)

The cost of a set of pins is per revision touched, not per package. fzakaria's insight: **a version pin is an INTERVAL of revisions, not a point** (ripgrep was at 13.0.0 across 541 consecutive channel bumps). So "fewest revisions that serve N pins" is not SAT; it is **activity selection**: sort pins by where their interval ENDS, walk them, and place a new revision at the end of any interval the last placed revision cannot reach. `O(n log n)`, and optimal, not an approximation. fzakaria reports 30 pins collapsing to ~10 revisions.

fzakaria's post also corrects an earlier claim of his: "constraints being satisfied" had been pattern-matched to SAT. It only stays polynomial because a pin is DEFINED to take the newest of its stretches; ~1.7% of (attr, version) pairs have holes (dropped and reintroduced), and allowing a choice of stretch makes it NP-complete (equivalent to vertex cover).

Exposed as `mvs solve` / `mvs lock minimize` and `mv.solvePins`, with a certificate of optimality.

**Footgun:** grouping pulls some pins BACKWARDS to an earlier revision that also shipped that version. The version string is identical but the CLOSURE is not: build inputs and dependencies changed across those revisions, so you may silently lose fixes.

### The index encoding problem (/2026/08/19)

Why the index is still JSON despite being the obvious bottleneck: `builtins.fromJSON` is eager, so one lookup costs the whole 5.3MB parse. fzakaria benchmarked `builtins.exec`, `builtins.importNative`, a giant `.nix` file (**slower** than the JSON) and `builtins.wasm` plus a patched `read_file_range` running a real SQLite VFS inside the evaluator. None of them shipped, because they need `allow-unsafe-native-code-during-evaluation`. Details in [[fzakaria-nix-eval-traps]].

### Other additions claimed

`daysBehind "tip" 7` for a soak/cooldown window; per-package-set provenance (`.multiverse` gives rev/date/release); a `mvs` CLI (`size`, `rdeps`, `identify`, `run`); a website at nixmultiverse.com; and it closed devenv's long-standing "pin a specific package" issue (cachix/devenv#16).

## Related cairns

- [[nix-shop]]
- [[nix-index-db-provenance]]
- [[comma-use-channel-trap]]
- [[fzakaria-blog-index]]
- [[fzakaria-nix-eval-traps]]
- [[fzakaria-flakes-critique]]
- [[fzakaria-nix-binary-cache]]
- [[fzakaria-method]]
