---
source: cairns/nix-cli-registry-add.md
tags: [nix-ref-generated, nix-ref-cli, nix-registry-add]
type: reference
status: active
verified: 2026-12-08
---

> nix registry add -- add/replace flake in user flake registry

# nix registry add

`nix registry add from-url to-url`

add/replace flake in user flake registry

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

- `--registry` *registry*: The registry to operate on.

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Set the `nixpkgs` flake identifier to a specific branch of Nixpkgs:

  ```console
  # nix registry add nixpkgs github:NixOS/nixpkgs/nixos-20.03
  ```

* Pin `nixpkgs` to a specific revision:

  ```console
  # nix registry add nixpkgs github:NixOS/nixpkgs/925b70cd964ceaedee26fde9b19cc4c4f081196a
  ```

* Add an entry that redirects a specific branch of `nixpkgs` to
  another fork:

  ```console
  # nix registry add nixpkgs/nixos-20.03 ~/Dev/nixpkgs
  ```

* Add `nixpkgs` pointing to `github:nixos/nixpkgs` to your custom flake
  registry:

  ```console
  nix registry add --registry ./custom-flake-registry.json nixpkgs github:nixos/nixpkgs
  ```

# Description

This command adds an entry to the user registry that maps flake
reference *from-url* to flake reference *to-url*. If an entry for
*from-url* already exists, it is overwritten.

Entries can be removed using [`nix registry
remove`](./nix3-registry-remove.md).

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* Set the `nixpkgs` flake identifier to a specific branch of Nixpkgs:

  ```console
  # nix registry add nixpkgs github:NixOS/nixpkgs/nixos-20.03
  ```

* Pin `nixpkgs` to a specific revision:

  ```console
  # nix registry add nixpkgs github:NixOS/nixpkgs/925b70cd964ceaedee26fde9b19cc4c4f081196a
  ```

* Add an entry that redirects a specific branch of `nixpkgs` to
  another fork:

  ```console
  # nix registry add nixpkgs/nixos-20.03 ~/Dev/nixpkgs
  ```

* Add `nixpkgs` pointing to `github:nixos/nixpkgs` to your custom flake
  registry:

  ```console
  nix registry add --registry ./custom-flake-registry.json nixpkgs github:nixos/nixpkgs
  ```

# Description

This command adds an entry to the user registry that maps flake
reference *from-url* to flake reference *to-url*, where *from-url*
must be a shorthand like 'nixpkgs' or 'nixpkgs/nixos-20.03'. If an
entry for *from-url* already exists, it is overwritten.

Entries can be removed using [`nix registry
remove`](./nix3-registry-remove.md).

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-registry]]
