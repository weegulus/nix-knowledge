---
source: cairns/nix-cli-edit.md
tags: [nix-ref-generated, nix-ref-cli, nix-edit]
type: reference
status: active
verified: 2026-12-08
---

> nix edit -- open the Nix expression of a Nix package in $EDITOR

# nix edit

`nix edit [installable]`

open the Nix expression of a Nix package in $EDITOR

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

- `--default-flake-schemas` *flake-ref*: The URL of the flake providing default flake schema definitions. [only: determinate 3.24.5-main.59ec5e4]

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--apply-to-installable`, `--call-package`, `--expr`, `--file`, `--override`, `--override-attrs`, `--override-from`, `--override-pkg`, `--with`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Open the Nix expression of the GNU Hello package:

  ```console
  # nix edit nixpkgs#hello
  ```

* Get the filename and line number used by `nix edit`:

  ```console
  # nix eval --raw nixpkgs#hello.meta.position
  /nix/store/fvafw0gvwayzdan642wrv84pzm5bgpmy-source/pkgs/applications/misc/hello/default.nix:15
  ```

# Description

This command opens the Nix expression of a derivation in an
editor. The filename and line number of the derivation are taken from
its `meta.position` attribute. Nixpkgs' `stdenv.mkDerivation` sets
this attribute to the location of the definition of the
`meta.description`, `version` or `name` derivation attributes.

The editor to invoke is specified by the `EDITOR` environment
variable. It defaults to `cat`. If the editor is `emacs`, `nano`,
`vim` or `kak`, it is passed the line number of the derivation using
the argument `+<lineno>`.

## doc (lix 2.95.4, lix 2.96.0)

**Note:** this command's interface is based heavily around [*installables*](./nix.md#installables), which you may want to read about first (`nix --help`).

# Examples

* Open the Nix expression of the GNU Hello package:

  ```console
  # nix edit nixpkgs#hello
  ```

* Get the filename and line number used by `nix edit`:

  ```console
  # nix eval --raw nixpkgs#hello.meta.position
  /nix/store/fvafw0gvwayzdan642wrv84pzm5bgpmy-source/pkgs/applications/misc/hello/default.nix:15
  ```

# Description

This command opens the Nix expression of a derivation in an
editor. The filename and line number of the derivation are taken from
its `meta.position` attribute. Nixpkgs' `stdenv.mkDerivation` sets
this attribute to the location of the definition of the
`meta.description`, `version` or `name` derivation attributes.

The editor to invoke is specified by the `EDITOR` environment
variable. It defaults to `cat`. If the editor is `emacs`, `nano`,
`vim` or `kak`, it is passed the line number of the derivation using
the argument `+<lineno>`.

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
