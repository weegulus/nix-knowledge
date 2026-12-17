---
source: cairns/hjem-clobber-persist.md
tags: [hjem, clobber, persistence, impermanence]
type: reference
status: migrated
verified: 2026-07-18
---

# hjem-clobber-persist

> Why hjem-managed files in a persisted directory stop updating on rebuild (clobber = false), the L/L+ mechanism, the option names, the global-clobber fix, diagnosis gotchas, the measured copy + clobber = true case, and the failure where an app-rewritten copy with clobber = false fails the whole activation.

hjem (`gh:feel-co/hjem`) is a file linker for NixOS home directories. Its default is `hjem.clobberByDefault = false`. That default silently breaks any hjem-managed file whose target lives in a **persisted directory** (for example one declared with the preservation module's `preserveAt`).

## The trap (root cause, verified 2026-07-11)

A hjem symlink created in one generation gets frozen on the persistent volume. On the next rebuild hjem builds the new store file, but with clobber = false it will NOT overwrite the already-existing symlink, so the target keeps pointing at the OLD store path forever. Config edits never take effect. It looks fine for files whose content never changes (the hash stays the same by luck) and bites the moment one is edited. The symlink stays pointed at the old store path across rebuilds AND reboots until it is manually unfrozen.

## Mechanism (from hjem source, modules/nixos/base.nix)

The linker manifest (`<hash>-manifest-<user>.json/manifest-<user>.json`, a directory containing the json) carries per-file `type` (symlink/copy) and `clobber`. The tmpfiles rule is:
```
"L${optionalString file.clobber "+"} '${file.target}' - - - - ${file.source}"
```
- `clobber = false` => `L`  => will not touch an existing target (the frozen link)
- `clobber = true`  => `L+` => recreates/clobbers every activation (always current)

**Newer activation, checked 2026-10-31:** the live activation script is `hjem-activate_-start`, which runs `hjem internal activate --manifest <new> --state /var/lib/hjem/manifest-<user>.json --skip-state-update --prefix .backup-` (the `hjem-cli` binary), read from `systemctl cat hjem-activate@<user>.service` and the script in the store. The tmpfiles `L`/`L+` rule above is what the 2026-07-11 source showed; do not assume it is how activation works in a newer hjem. The manifest shape is unchanged (`files[]` with `target`, `type`, `clobber`, `permissions`). What the binary does on a first declaration over an app-written file was not observed.

## Option names (from modules/common/user.nix)

- `hjem.clobberByDefault`: global, default false
- `hjem.users.<name>.clobberFiles`: per-user default (mkDefault of global)
- `hjem.users.<name>.files.<path>.clobber`: per file. `xdg.config.files.<path>` carries it too (same fileType).

## The fix: global clobber ON, opt OUT the writable files

Set `hjem.clobberByDefault = true;` in the module that imports `inputs.hjem.nixosModules.default`, then `clobber = false` on the few `type = "copy"` files that are written from outside nix.

Invariant: **type = copy => clobber = false, everything else => clobber = true.** Copy-type files are the writable or materialized ones (written by an app, or at runtime); clobber = true would overwrite live edits on every rebuild, which is silent data loss. Symlinks point to the immutable store, so clobbering just re-points them, which is always safe. This also fixes the freeze for ANY persisted directory with hjem symlinks. Verified in the built manifest (the symlink had clobber = true, the copy files clobber = false).

## To manually unfreeze one stale link (without changing config)

Remove the symlink so the target is empty, then re-run activation: `sudo systemctl restart hjem-activate@<user>.service` (or a switch rebuild). With the target gone, even clobber = false relinks it.

## Diagnosis gotchas

- **A test activation (`nh os test`, see [[nh-os-test-writes-no-profile]]) DOES run hjem activation and repoint symlinks** (measured 2026-09-23). What a test activation does not do is survive a reboot (it writes no profile generation). Neither a test nor a switch helps a clobber = false frozen symlink in a persisted directory.
- **Validate:** build the host toplevel, then inspect the built manifest for clobber values. Nix store mtimes are all epoch, so manifests cannot be sorted by "newest"; grep every `*-manifest-<user>.json` for the target's clobber value to find the fresh one.

## The copy + clobber = TRUE case (measured 2026-10-11)

Everything above is about `clobber = false` freezing. The inverse needs its own test: **does a `type = "copy"` file with `clobber = true` re-materialise over an existing read-only 444 copy inside a persisted bind?** The invariant (copy => clobber = false) means a tree following it never has that combination.

It does. Measured with two copy-type files in a persisted directory: one test activation, no reboot, no manual `rm` needed. Both files sat at mode 444, hjem re-copied the one whose content changed and left the other alone (same hash, same mtime), and the mode stayed 444.

**So the invariant is about INTENT, not mechanism.** `copy` means "this file must be a real file, not a symlink". `clobber = false` means "something other than the repo writes this". Those are independent questions, and they come apart for files an app requires to be real files (for example because its loader skips symlinks) while the content is still purely store-derived and must track the repo. State the rule as:

> `clobber = false` iff something outside nix writes the file. `type = "copy"` iff a symlink will not do. Decide them separately.

The old rule's rationale still holds where it was aimed: files that are genuinely written from outside need `clobber = false`.

## clobber = false copies DO take repo changes on activation (measured 2026-11-03)

Two `type = "copy"`, `clobber = false` files had their repo copies changed and two test activations were run (hjem linked the new files, `hjem-activate@<user>` exited 0). Afterwards the LIVE files held the new values. `/var/lib/hjem/manifest-<user>.json` (world readable, `files[]` with `target`, `type`, `clobber`, `source`) lists both as `copy` / `clobber = false` with fresh store sources, so they were not skipped for being declared clobber-off.

So the statement "a clobber = false file never receives a repo change" does not hold for the `hjem internal activate` binary, at least when the live file is unmodified since its last deploy. NOT observed in that run: what happens when the app has rewritten the live file (see the next section), and whether the application was running during the activation.

## An app-rewritten copy fails the whole activation (observed 2026-11-22)

A `type = "copy"`, `clobber = false` settings file was rewritten by its app, and the repo source was then changed to be byte-identical to the live file. A test activation ran and failed with:

`ERROR hjem failed error=built-in linker activation failed: 1 target(s) differ from the old manifest while clobber is disabled:` followed by the target path.

Raw data read after it: the OLD manifest's source for that target was the previous content, the live file was the new app content, and the NEW manifest's source was the new content, identical to the live file. So the activation binary compares the live target with what it deployed LAST time, not with what it is about to deploy, and refuses even when the new content would change nothing. It fails `hjem-activate@<user>` as a whole: nothing else in that generation gets linked (a newly declared file was missing), and `switch-to-configuration` exits 4.

Workaround: move the live file aside (`mv <file> <file>.live`), then run the activation again; with the target absent hjem copies the new source, the result is byte-identical to `.live`, and the rest of the generation links. The app must not save in between, or the file comes back and the same refusal repeats.

Consequence: a `copy` + `clobber = false` file that its app has modified will hit this refusal on a later activation where the source changed too. The refusal text itself says it only happens "while clobber is disabled", so `clobber = true` on that file avoids it, at the cost of reverting any in-app change on the next activation. The case where the source did NOT change was not tested.

## Related cairns

- [[preservation]]
- [[nh-os-test-writes-no-profile]]
