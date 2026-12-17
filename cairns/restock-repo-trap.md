+++
name = "restock-repo-trap"
description = "How to run nix-shop's `restock` correctly, and the ways it fails quietly: `--repo` defaults to `.` and flake.lock beats a pins lockfile so a bare run reads nix-shop's own nixpkgs pin and appends nothing, and paired-rev is only updated when asked."
type = "reference"
tags = ["nix-shop", "shop", "restock", "nixpkgs", "index", "trap"]
related = ["shop-index-generation", "nix-shop", "nix-index-db-provenance"]
status = "migrated"
verified = 2026-10-21
+++

# restock: the repo trap

`restock` is the nix-shop command that extends the revision index (`index/revisions.json`, `versions.json`, `paired-rev`) up to a chosen nixpkgs revision. Two of its defaults are wrong for the case where the nixpkgs pin lives in a different repository than the index (the nix-shop checkout), and both fail quietly. Tool overview: [[nix-shop]]; how the index is built: [[shop-index-generation]].

## The command shape

Run it with the working directory at the nix-shop checkout, and pass `--repo` pointing at the repository that holds your nixpkgs pin, plus `--nix-index-lock` pointing at the flake.lock of the nix-index-database source you use:

In short: `restock --repo <repo holding the nixpkgs pin> --nix-index-lock <nix-index-database source>/flake.lock`.

`--clone` is not needed when the wrapper has the clone path baked in through `SHOP_CLONE` (the NixOS module's `programs.shop.clone` option does that in `restock.nix`). Take the nix-index-database source path from the CURRENT lock file rather than reusing an old store path, since it moves on every update. The `flake.lock` in that source has `.nodes.nixpkgs.locked.rev`.

## Trap 1: `--repo` defaults to `.`, and flake.lock wins

`resolve-pin` in `tools/restock.nu` tries these in order, and the first hit wins: `--pin` (a 40-hex revision or a channel), then `<repo>/flake.lock` (via root, inputs, node; follows chains resolve), then a pins lockfile in the repo if one exists, then `<nixpkgs>/.git-revision`.

nix-shop has its own `flake.lock` with a nixpkgs input. A bare `restock` from the nix-shop root therefore hits the `flake.lock` step, resolves nix-shop's own development pin, and never reaches the pin of the repo you meant. Measured 2026-08-20: that pin was `f13ff45afd1b`, the exact revision the index was already tipped at. It would have printed `pin from flake.lock input 'nixpkgs'`, appended zero revisions, and exited 0.

The failure looks identical to a successful no-op restock. The pin source line is the only tell, and it scrolls past. The underlying design problem is that `--repo` and `--index` want different repositories (the pin lives in your own repo, the index lives in nix-shop), but only one of them is cwd-relative, so the defaults conflate them.

## Trap 2: cwd still has to be the nix-shop checkout

`--index` defaults to the bare relative string `index`. Changing into nix-shop first is therefore correct, as long as it is paired with an explicit `--repo`. Running from the other repository instead does not fix trap 1.

## Trap 3: paired-rev is opt-in

restock rewrites `index/paired-rev` only if `--paired-rev` or `--nix-index-lock` is passed. Neither has a default. The module option `programs.shop.pinned` is `null` by default, and `options.nix` documents that as "defaults to the index's own paired-rev". So paired-rev is what a bare `shop rg` resolves against, and it silently keeps pointing at the previous update's database.

The value wanted is the nixpkgs revision the new nix-index-database was built from, which is the `nixpkgs` node of that flake's own `flake.lock`, not the nix-index-database pin itself. Confirm it landed with `grep -n <rev> index/revisions.json`; an offset near the tail means exact pairing holds.

## A restock does not reach consumers by itself

The module imports from `inputs.nix-shop.nixosModules.default`, and `options.nix` defaults `index` to `../index`, relative to the pinned store copy, not to a local checkout. A local restock plus commit changes nothing for a consumer of the flake input. The order is: restock; commit in the nix-shop repo; push; update the nix-shop input in the consuming flake.

As a way to test before pushing, `programs.shop.index` is `types.path`, so pointing it at a local checkout's `index` directory should work. Unverified, never run.

## What to watch in the output

- The pin line should name the repo you meant, not `flake.lock input 'nixpkgs'` from nix-shop itself: if it says `flake.lock`, STOP.
- A revision count of `+0` means you hit trap 1.
- A missing `paired with <rev>` line means you hit trap 3.

The one real error worth stopping on is `warning: N new revisions predate the current tail`. That is the offset-inversion case from [[shop-index-generation]] and it means `--rebuild`, not a merge. It was measured at one inversion in 1383 bumps, so it almost never fires, which is why it is easy not to recognise when it does.

## Measured behaviour, 2026-10-21

With the corrected command run from the nix-shop checkout:

- The output matched the list above: a pin line naming the right repo, a positive revision count, and a `paired with <rev>` line. The paired rev was present in `revisions.json`, so exact pairing held.
- `--threads` and `TMPDIR` are not requirements, but `index.py` calls `tempfile.mkdtemp` with no dir, so scratch lands in the default temp directory. A bare run uses 12 threads, each holding a nixpkgs checkout (the docs say roughly 300 MB), so where the temp filesystem is small set `TMPDIR` first. Peak usage was NOT measured, and it was not verified that the checkouts landed under `TMPDIR`.
- Append-only was checked rather than trusted: the committed `index/revisions.json` against the new file showed the old entries identical, and zero old `(attr, version)` pairs missing from the new `versions.json`.
- A restock changes the working copy only: `index/paired-rev`, `revisions.json` and `versions.json` show as modified, and nothing reaches consumers until the commit, push and input update above.
- The docs carry the numbers too. The README `Status` block and `docs/index.md` repeat the revision, attribute and pair counts and the paired-rev link, and they drift if not updated. Update them in the same commit as the restock.

## Repository

- https://github.com/weegs710/nix-shop
