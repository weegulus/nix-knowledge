---
source: cairns/hjem-copy-permissions.md
tags: [hjem, nixos, permissions, copy, config-files]
type: reference
status: migrated
verified: 2026-08-22
---

# hjem-copy-permissions

> hjem files with type = "copy" land read-only (mode 444, copied from the nix store); apps that truncate-write their config need permissions = "0644" or their saves fail with EACCES.

hjem `type = "copy"` files are materialized as a copy of the read-only nix-store source, so they land **mode 444 (read-only)** by default.

## The trap

An app that saves settings by **truncate-writing in place** (Node `writeFileSync`, i.e. open `O_WRONLY|O_TRUNC` on the existing file) gets **EACCES on a 444 file** -- even as the owner, because POSIX checks mode bits, not ownership (only root bypasses). The save fails silently (the app logs an error), the file stays at its seed, and anything that reads the file back captures nothing.

## The fix

Set `permissions = "0644"` on the copy file (a per-file hjem option, verified in hjem `lib.nix`: "Permissions (in octal) to set on the target path", valid on copy-type). Then the app can truncate-write it. The combined declaration is shown in the last section below.

Gotcha: `clobber = false` will NOT re-chmod an already-existing 444 file on rebuild. If the stale 444 file is dataless (a seed), `rm` it and re-activate so it is recreated at 0644.

## Apps that do not need this

Some apps are `type = "copy"` too and work fine at 444:
- An editor whose settings save is a **replace** (atomic write via temp file + rename) needs write permission on the DIRECTORY, not the file, so it tolerates a 444 original and leaves a fresh file (it ended up mode 600).
- A tool whose config on disk is only ever exported from live state and never written back does not need the file writable.
- An app that truncate-writes the file AND has its contents read back by something else does need the file itself writable.

Rule of thumb: a copy file that is read back + an app that writes it in place => `permissions = "0644"`. See [[hjem-clobber-persist]] for the persistence side.

## Symlinks, and a failure that is not an obvious EACCES

An app whose config files are hjem **symlinks into the store** has the same problem from the other direction: its settings writes fail silently and leave litter on every exit. A common write pattern shows why: write `<name>.temp`, copy `<name>` to `<name>.bak`, then copy the temp over `<name>`. On a read-only target the last copy fails, the function returns early and **never removes the temp**. The symptom is a config dir accumulating `.bak` and `.temp` beside every managed file, with the real file never changing. The `.bak` also lands at mode 444, because `copy_file` copies the store's permissions.

The fix is the same shape as above, and it works as a general pattern for any app that writes its own config:

```nix
seed = source: { inherit source; type = "copy"; clobber = false; permissions = "0644"; };
```

**Three parts, not one.** `type = "copy"` (a symlink can never be written), `permissions = "0644"` (a copy inherits 444 from the store), and `clobber = false` (or the next rebuild throws the user's changes away). If the root filesystem is ephemeral, also persist the containing directory.

**It also needs a way to sync changes back**, or the repo silently drifts from reality: copy + `clobber = false` + persisted means the repo file becomes a first-boot seed and nothing more (see [[hjem-clobber-persist]]).

## Related cairns

- [[hjem-clobber-persist]]
