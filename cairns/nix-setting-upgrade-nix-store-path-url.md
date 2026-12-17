+++
name = "nix-setting-upgrade-nix-store-path-url"
description = "nix.conf setting upgrade-nix-store-path-url -- Used by `nix upgrade-nix`, the URL of the file that contains the store paths of the latest Nix release."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-upgrade-nix-store-path-url"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: upgrade-nix-store-path-url

`upgrade-nix-store-path-url = ...` in nix.conf, `--upgrade-nix-store-path-url` / `--option upgrade-nix-store-path-url ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"https://github.com/NixOS/nixpkgs/raw/master/nixos/modules/installer/tools/nix-fallback-paths.nix"` |  |
| nix 2.36.0 | yes | `"https://github.com/NixOS/nixpkgs/raw/master/nixos/modules/installer/tools/nix-fallback-paths.nix"` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `""` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `"https://github.com/NixOS/nixpkgs/raw/master/nixos/modules/installer/tools/nix-fallback-paths.nix"` |  |
| nixdram 2.36.0-4 | yes | `"https://github.com/NixOS/nixpkgs/raw/master/nixos/modules/installer/tools/nix-fallback-paths.nix"` |  |
| nixsuper 2.35.0pre-b327961 | yes | `"https://github.com/NixOS/nixpkgs/raw/master/nixos/modules/installer/tools/nix-fallback-paths.nix"` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Used by `nix upgrade-nix`, the URL of the file that contains the
store paths of the latest Nix release.

## doc (determinate 3.24.5-main.59ec5e4)

Deprecated. This option was used to configure how `nix upgrade-nix` operated.

Using this setting has no effect. It will be removed in a future release of Determinate Nix.
