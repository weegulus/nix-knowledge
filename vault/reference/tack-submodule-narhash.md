---
source: cairns/tack-submodule-narhash.md
tags: [tack, submodules, narhash, fetchtree, nix, gotcha]
type: reference
status: migrated
verified: 2026-08-08
---

# tack-submodule-narhash

> tack's locked narHash for a submodule git pin is incompatible with nix builtins.fetchTree, and eval dies with 'NAR hash mismatch'. Fix by patching pins.lock.json narHash to nix's own fetchTree value; tack update clobbers the patch.

Hit live 2026-08-08 adding a pin with `submodules = true` to tack (manic-systems/tack): the build died with `NAR hash mismatch expected tb76 got aUCr`. Nix's value was computed with `nix eval --raw --expr '(builtins.fetchTree {...}).narHash'` (= tb76), the lock was patched, and the build succeeded. The root cause was read in tack `fetch/git/mod.rs` versus nix's fetchTree submodule serialization.

Adding a tack pin with `submodules = true` (see [[tack-inputs]]) locks a narHash that nix's `builtins.fetchTree` does not agree with. The build dies at eval:

```
error: NAR hash mismatch in input 'git+https://github.com/.../repo.git?...&submodules=1',
       expected 'sha256-tb76...' but got 'sha256-aUCr...'
```

## Why (tack source versus nix)

tack fetches its own way: `fetch/git/mod.rs` `fetch_tree_into` does `checkout(...submodules...)`, then `remove_root_git_dir(dir)` (strips only the root `.git`), then `nar::hash_path`, and that is the hash it writes to the lock. nix's `builtins.fetchTree` with `submodules = 1` serializes the submodule tree its own way (it handles submodule gitlinks and the shallow fetch differently). The two NARs differ, so the lock's hash is wrong from nix's point of view. This is a tack bug, not a config error. `tack update` recomputes with tack's fetcher and gets the same wrong hash, so re-running update does not fix it.

## The fix: put nix's own hash in the lock

Compute what `builtins.fetchTree` actually produces (omit narHash so it computes fresh):

```
nix eval --raw --extra-experimental-features 'nix-command flakes' --expr '(builtins.fetchTree {
  type = "git";
  url = "https://github.com/OWNER/REPO.git";
  ref = "refs/tags/vX.Y.Z";
  rev = "<the locked rev>";
  submodules = true;
}).narHash'
```

Then hand-edit that value into the pin's `narHash` in `.tack/pins.lock.json`. `fetchTree node` now passes nix's own hash, it matches, and the build proceeds. (In the measured case tack wrote `aUCr...` and nix wanted `tb76...`.)

## The trap: tack update re-clobbers it

Any `tack update` (all pins) or `tack update <name>` rewrites the lock with tack's fetcher hash, breaking the pin again. After a tack update that touches a submodule pin, re-patch. If that gets tedious, script a post-update fixup that recomputes via `builtins.fetchTree` and rewrites the lock.

## Note

The error's expected/got labels can read backwards from what you would guess. Do not chase the label direction. The actionable fact is that tack's hash differs from fetchTree's hash for submodule pins; make the lock hold fetchTree's.

## Related cairns

- [[tack-inputs]]
