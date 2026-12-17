+++
name = "cachix-measure-first"
description = "Before standing up a binary cache for a project, measure your OWN output against the closure. A wrapper-and-script flake can have a few KB of own output inside a closure of hundreds of MB, so a dedicated cache changes nothing. Two other traps: a module doing pkgs.callPackage is uncacheable by its author, and fetchTree-by-narHash source fetches are outside what a binary cache does at all."
type = "reference"
tags = ["cachix", "nix", "binary-cache", "closure", "attic", "measurement"]
related = []
status = "migrated"
verified = 2026-08-14
+++

Measured 2026-08-14 with `nix path-info` on a closure and on a project's own store paths. A cache for a small wrapper project looks reasonable, and one measurement kills the idea. The measurement generalizes.

## The rule

**Before standing up a binary cache, work out what fraction of the closure is actually yours.** Everything that came from nixpkgs is already on `cache.nixos.org` for every user, cache or no cache. A project only ever caches the derivations it builds itself.

```bash
nix path-info -S <out>                      # total closure size
nix-store -qR <out>                         # everything in it
nix path-info -s <each-of-your-own-paths>   # -s is the path alone, -S is its closure
```

Sum the project's own paths and compare to the total. That ratio is the entire value proposition.

## What the ratio looks like

For a small wrapper-and-script flake the project's own paths are typically a few KB inside a closure of hundreds of MB, and everything else comes from nixpkgs. A dedicated cache would host a few KB and change nothing for anyone.

Such own paths come from derivations that do nothing expensive: one that cats a file, one that copies a few files, a `writeShellScriptBin`-style script, a `runCommand` running `makeWrapper`. They build essentially instantly from scratch, so there is no build cost to buy back.

The tell: **if nothing in the project compiles, there is probably nothing to cache.** Wrapper-and-script projects are almost all closure and almost no build.

## Trap 2: pkgs.callPackage in a module makes the output uncacheable by construction

A module that does

```nix
packages = pkgs.callPackage ../packages.nix { ... };
```

uses `pkgs`, which is the **consumer's** nixpkgs, not the flake's. So every user's build produces store paths derived from their own tree, which the author has never seen and could not have pushed. Module consumers cannot be cached by the upstream author at all; only the flake outputs (`nix run <ref>#thing`) can be.

This is usually the right design for a wrapper (users get it linked against their own nixpkgs), it just means "publish a cache" and "expose a module" pull against each other.

Module options that feed the derivation make it worse. If an option is turned into something like a wrapper `--set VAR ...`, a consumer's build can never match the bare flake output regardless of nixpkgs alignment.

## Trap 3: source fetches are not cacheable by a binary cache

The slow operation in such a project is the first use of any given nixpkgs revision, which fetches that nixpkgs tree (roughly 300 MB). That is a `fetchTree`-by-narHash source fetch, not a derivation build. **A binary cache does not touch it.** The biggest cost a user actually pays is structurally outside the thing being proposed to fix it.

Always ask what the slow part is before assuming a binary cache addresses it.

## When this flips

The moment a project contains something that actually builds (a patched or vendored interpreter, a Rust or C helper, anything with a compiler in the loop) the ratio inverts and the cache becomes obviously worth it. This is "measure first", not "never bother".

The push step itself is small: build the flake outputs consumers will actually ask for with `nix build --no-link --print-out-paths`, then pipe the closure of those paths into `cachix push`. Consumers evaluate the pushed commit, so the paths pushed have to be the ones their nix will request.

## Cachix mechanics

Observed with the 1.11.1 CLI:

- **There is no `cachix create`.** The CLI is authtoken, config, generate-keypair, use, remove, push, watch-exec, watch-store, import, pin, daemon. Caches are made in the web UI at `app.cachix.org`; the CLI help says so itself.
- **Per-cache tokens exist**, scoped read and/or write, so one token need not be able to write every cache.
- `cachix push <name>` reads store paths **from stdin**, hence the pattern `nix-store -qR <path> | cachix push <name>`.
- The free tier is documented as 5 GB for open source. **The pricing page states no limit on the NUMBER of caches**, and neither does the getting-started doc. The limit is UNKNOWN from public docs.
