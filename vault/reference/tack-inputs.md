---
source: cairns/tack-inputs.md
tags: [tack, inputs, pins, flake, submodules, follows]
type: reference
status: migrated
verified: 2026-08-08
---

# tack-inputs

> How tack (manic-systems/tack) manages inputs: pins.toml declares and pins.lock.json locks, all_follow applies to every pin (exclude_follow opts out per pin), tack evaluates pinned flake outputs so inputs.X.packages.<sys> is real, and --submodules downgrades github to git to recurse submodules.

Grounded in tack source at `manic-systems/tack` @671d4a7 (`pins.rs`, `fetch/resolve.rs`, `lock.rs`, `fetch/git/mod.rs`, README) and the vendored `.tack/default.nix` resolver, 2026-08-08. A real pin was added end to end and `all_follow` and the submodule fetch were observed. The resolver mechanisms were re-read at pin 62a67545 and still held. Later notes below are dated.

"Flakeless tack" does not mean "no inputs". A project can pin many external inputs through tack the same way it pins nixpkgs; its `flake.nix` can be a one-line shim and the real input plumbing lives in `.tack/`.

## The mechanism

- **`.tack/pins.toml`** declares inputs. `[inputs.<name>] url = "gh:owner/repo/ref"`. Shorturls live in `[shorturls]` (for example `gh = "github:{path}"`). The github url scheme is `github:owner/repo[/ref]`, so the third path segment pins the ref (branch or tag).
- **`.tack/pins.lock.json`** locks each: `{type, owner/repo (or url), rev, narHash, lastModified}`.
- **`.tack/default.nix`** is the tack-managed resolver (header: "delete this line to take ownership"). `tack init --resolver` regenerates it; `tack add` will tell you the resolver is out of date and to re-run that. It fetches each pin with a bare `fetchTree node`.
- **A consumer imports it**: `sources.tack = import ./.tack`, so `tack` is the fully resolved pin set and `inputs.<name>` is any declared pin. No edit to the consuming expression is needed to add one: adding to `pins.toml` makes it a key on the set.

## all_follow applies to every pin, exclude_follow is the opt-out

`[all_follow] nixpkgs = "nixpkgs"` does not have to be repeated per input. In the resolver, `followsFor pin` computes `rules = removeAttrs all_follow (pin.exclude_follow or [])`. So every pin follows your nixpkgs by default; a pin opts out with `exclude_follow = ["nixpkgs"]`, for example to keep a build that is keyed to an upstream binary cache, so its derivations match what that cache built. To make a new input compile against your nixpkgs, add nothing, it just follows. The follow was traced into a real input's eval via `mkCallerInputs`: the pinned flake's `outputs = { self, nixpkgs }` gets called with your nixpkgs. Checked again at tack `00f9b58` (1.0.1): eval of a pin with the exclude gave the flake's own output path.

## tack evaluates the pinned flake's outputs

For a flake pin (`pin.flake or true`, the default), `loadPin -> evalTopFlake -> evalFlake` does `outputs = raw.outputs (callerInputs // { self = result; })` and merges them in. So `inputs.<name>.packages.x86_64-linux.default` is a real reachable derivation, not just a source tree. (A `type = "fetch"` / `flake = false` pin is source-tree-only.)

## --submodules downgrades github to git and recurses

A flake that hard-relies on `inputs.self.submodules = true` is not honored by tack on its own, because a github tarball has no submodules. The fix is the pin-side `submodules = true` (CLI: `tack add <name> <url> --submodules`). In `fetch/resolve.rs`, `fetch_tree_into` calls `downgrade_forge_for_submodules`: a `Source::Github` with submodules gets rewritten to `Source::Git { url = github.com/owner/repo, ... }`, cloned with submodules recursed (`fetch/git/mod.rs` `update_submodules`), and locked as `type = "git", submodules = true`. The vendored resolver then `fetchTree`s that git node with submodules present.

The resulting locked narHash is incompatible with nix's `builtins.fetchTree` -- see [[tack-submodule-narhash]]. That bites on the next build.

## Adding a submodule pin

The sequence: `tack add <name> gh:<owner>/<repo>/<tag> --submodules`, then `tack init --resolver` (tack says the resolver is stale), then patch the lock narHash (see [[tack-submodule-narhash]]), then rebuild.

A pin can track a branch instead of a tag the same way, since the third segment of the url pins a ref.

## Removing a pin

A pin that nothing consumes is still declared, locked and fetched on every update, so it is worth removing. To check whether anything still uses one, search for its name with `rg --hidden` and, for the declaration, over `.tack`. The `--hidden` matters: `.tack` is a dot directory and ripgrep skips it by default, so a first pass comes back empty and looks like "nothing declares this", which is the opposite of true. See [[empty-grep-is-not-absence]].

A by-hand removal touches three places: the `[inputs.<name>]` block in `pins.toml`, the `$declared` line in `pins.lock.json`, and the locked entry in `pins.lock.json`. Afterwards check that the set of `pins.toml` inputs equals the set of locked entries equals `$declared`, that the JSON is still valid, and that `tack tree` reads it back. `tack rm` exists (`tack --help`) and does the same, so prefer the tool that owns the files.

## Command list

`tack help` at 1.0.1: init, update (`--accept`, `--exclude`), look, verify, tree, add, rm, alias, freeze, unfreeze, signer, patch, materialize, dedup, undo, redo. That version's resolver header lists `nestedGroups topFollows` on top of the older capabilities; `tack init --resolver` writes it.

## Related cairns

- [[tack-submodule-narhash]]
- [[nixpkgs-channel-tarball-pin]]
- [[tack-github-token]]
- [[version-attr-is-not-the-rev]]
- [[nixpkgs-ships-the-module]]
- [[empty-grep-is-not-absence]]
