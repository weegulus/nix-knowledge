---
source: cairns/nix-cli-store-delete.md
tags: [nix-ref-generated, nix-ref-cli, nix-store-delete]
type: reference
status: active
verified: 2026-12-08
---

> nix store delete -- delete paths from the Nix store

# nix store delete

`nix store delete installables...`

delete paths from the Nix store

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## flags

- `--also-referrers` : Also allow deletion of any referrers of the specified paths. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--default-flake-schemas` *flake-ref*: The URL of the flake providing default flake schema definitions. [only: determinate 3.24.5-main.59ec5e4]
- `--delete-closure` : Also attempt to delete all paths in the given paths' closures. [only: lix 2.95.4, lix 2.96.0]
- `--ignore-liveness` : Do not check whether the paths are reachable from a root.
- `--skip-alive` / `--skip-live` (alias) : Do not emit errors when attempting to delete something that is still alive, useful with --recursive. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--skip-live` : Skip deleting any paths that are reachable from a root. [only: lix 2.95.4, lix 2.96.0]
- `--stdin` : Read installables from the standard input. No default installable applied.
- `--unlink` : Unlink specified GC roots before deleting them [only: lix 2.95.4, lix 2.96.0]

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--all`, `--apply-to-installable`, `--call-package`, `--derivation`, `--expr`, `--file`, `--override`, `--override-attrs`, `--override-from`, `--override-pkg`, `--recursive`, `--with`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Delete a specific store path:

  ```console
  # nix store delete /nix/store/fdhrijyv3670djsgprx596nn89iwlj2s-hello-2.10
  ```

* Garbage collect a closure:

  ```console
  # nix store delete --recursive --skip-alive nixpkgs#hello
  ```

* Garbage collect a closure including dead referrers of the closure:

  ```console
  # nix store delete --recursive --skip-alive --also-referrers nixpkgs#hello
  ```

# Description

This command deletes the store paths specified by [*installables*](./nix.md#installables),
but only if it is safe to do so; that is, when the path is not
reachable from a root of the garbage collector. This means that you
can only delete paths that would also be deleted by `nix store
gc`. Thus, `nix store delete` is a more targeted version of `nix store
gc`.

With the option `--ignore-liveness`, reachability from the roots is
ignored. However, the path still won't be deleted if there are other
paths in the store that refer to it (i.e., depend on it).

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* Delete a specific store path:

  ```console
  # nix store delete /nix/store/yb5q57zxv6hgqql42d5r8b5k5mcq6kay-hello-2.10
  ```

# Description

This command deletes the store paths specified by [*installables*](./nix.md#installables),
but only if it is safe to do so; that is, when the path is not
reachable from a root of the garbage collector. This means that you
can only delete paths that would also be deleted by `nix store
gc`. Thus, `nix store delete` is a more targeted version of `nix store
gc`.

With the option `--ignore-liveness`, reachability from the roots is
ignored. However, the path still won't be deleted if there are other
paths in the store that refer to it (i.e., depend on it).

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-store]]
