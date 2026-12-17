+++
name = "nix-cli-registry-resolve"
description = "nix registry resolve -- resolve flake references using the registry"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-registry-resolve"]
related = ["nix-reference", "nix-cli-registry"]
status = "active"
verified = "2026-12-08"
+++

# nix registry resolve

`nix registry resolve flake-refs...`

resolve flake references using the registry

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Resolve the `nixpkgs` and `blender-bin` flakerefs:

  ```console
  # nix registry resolve nixpkgs blender-bin
  github:NixOS/nixpkgs/nixpkgs-unstable
  github:edolstra/nix-warez?dir=blender
  ```

* Resolve an indirect flakeref with a branch override:

  ```console
  # nix registry resolve nixpkgs/25.05
  github:NixOS/nixpkgs/25.05
  ```

# Description

This command resolves indirect flakerefs (e.g. `nixpkgs`) to direct flakerefs (e.g. `github:NixOS/nixpkgs`) using the flake registries. It looks up each provided flakeref in all available registries (flag, user, system, and global) and returns the resolved direct flakeref on a separate line on standard output. It does not fetch any flakes.

The resolution process may apply multiple redirections if necessary until a direct flakeref is found. If an indirect flakeref cannot be found in any registry, an error will be thrown.

See the [`nix registry` manual page](./nix3-registry.md) for more details on the registry.
