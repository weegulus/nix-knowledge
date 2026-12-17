---
source: cairns/nix-add-fixed-has-no-gcroot.md
tags: [nix, requirefile, gcroot, nix-gc, add-fixed, no-link, prefetch, persistence]
type: reference
status: migrated
verified: 2026-08-22
---

# nix-add-fixed-has-no-gcroot

> `nix-store --add-fixed`, `nix build --no-link` and `nix flake prefetch` create store paths with no GC root, so a scheduled nix-gc deletes them. requireFile then fails with 'add the dump to the store', which reads like a wrong hash. Fix: --add-root --indirect into a persistent gcroots directory, or finish before the timer fires.

`nix-store --add-fixed sha256 <file>` puts a file in the store and prints a valid path. It does **not** create a GC root. The path is live only until something collects garbage.

Measured 2026-08-22: a file added to the store (sha256 verified) shortly before a scheduled nix-gc timer fired was gone minutes after the timer ran. Age does not protect a path: every unreachable path goes, including ones built or added minutes earlier.

## The failure mode is misleading

`requireFile` does not say "that path was collected." It fails with `error: Cannot build '/nix/store/...drv'` followed by its own `message` (typically "Add the dump to the store with `nix-store --add-fixed sha256 <file>`") and an `Output paths:` line. That reads like a hash mismatch. It is not. The hash was right and the **output path it names is exactly the one that was added earlier** -- it is simply no longer valid. Check with `nix path-info` on the named output path before assuming anything about the hash.

## The fix

Add the file, then root the result:

- `p=$(nix-store --add-fixed sha256 "$file")`
- create a directory to hold the roots (one that survives reboots, see below)
- `nix-store --add-root <gcroot-dir>/<name> --indirect -r "$p"`

`--indirect` registers the symlink itself as the root, so the root lives in your own directory rather than in `/nix/var/nix/gcroots` (no sudo needed) and it holds as long as the symlink does.

**The directory must survive a reboot.** On an ephemeral root **that matters** -- a gcroot symlink in a tmpfs home is no better than no root at all. Put it in a persisted directory and check the persist list before choosing where. See [[preservation]].

## Verify it both ways

"I added a root" and "the GC will spare it" are different claims:

```
nix-store --gc --print-roots | grep <name>   # the root exists
nix-store --gc --print-dead  | grep <name>   # the OUTPUT PATH must be absent
```

The dead list will still show the `.drv` and any stale mount units with a matching name -- those are fine. The thing that must not be there is the store path itself. (`--print-dead` is slow and can take minutes, so run it in the background rather than assuming it hung.)

## The same applies to scratch builds and prefetches

Scratch work that builds things with `nix build --no-link` or fetches source trees with `nix flake prefetch` loses all of those outputs when the gc timer fires: nothing roots them. A system's own nixpkgs pin survives because the system profile roots it.

- `--no-link` and `flake prefetch` create NO root, same as `--add-fixed`. A gc option such as `--delete-older-than` only prunes old generations; every unreachable path still goes, including ones built minutes ago.
- The failure looks like `ls: cannot access '/nix/store/...'`, or a script that silently produces empty output because a missing store binary's stderr was discarded.
- Re-fetching a prefetched source at the same locked rev lands on the SAME store path (content addressed), so sources are cheap to restore; source builds are not.
- Rule for scratch work: **finish everything that reads an unrooted store path before the gc timer fires, or add a root first** -- do not discover it the next morning.
- **Trigger: any `nix build --no-link`, `nix flake prefetch`, `--add-fixed`, or a plan that reads `/nix/store` paths across more than an hour.**

## Hand over a real path

The command as written in `requireFile`'s message takes a **bare filename**, resolved against the cwd. Copied verbatim and run from another directory it fails with `error: path '...' does not exist`, because the file only ever existed elsewhere. Give an absolute path when passing that command on.

## Related cairns

- [[nix-vendored-source-traps]]
- [[preservation]]
