+++
name = "nix-cli-registry-list"
description = "nix registry list -- list available Nix flakes"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-registry-list"]
related = ["nix-reference", "nix-cli-registry"]
status = "active"
verified = "2026-12-08"
+++

# nix registry list

`nix registry list `

list available Nix flakes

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Show the contents of all registries:

  ```console
  # nix registry list
  user   flake:dwarffs github:edolstra/dwarffs/d181d714fd36eb06f4992a1997cd5601e26db8f5
  system flake:nixpkgs path:/nix/store/jschy88crdk7jqqbk1p2b4l1c9gljl9b-source?lastModified=1605220118&narHash=sha256-Und10ixH1WuW0XHYMxxuHRohKYb45R%2fT8CwZuLd2D2Q=&rev=3090c65041104931adda7625d37fa874b2b5c124
  global flake:blender-bin github:edolstra/nix-warez?dir=blender
  global flake:dwarffs github:edolstra/dwarffs
  …
  ```

# Description

This command displays the contents of all registries on standard
output. Each line represents one registry entry in the format *type*
*from* *to*, where *type* denotes the registry containing the entry:

* `flags`: entries specified on the command line using `--override-flake`.
* `user`: the user registry.
* `system`: the system registry.
* `global`: the global registry.

See the [`nix registry` manual page](./nix3-registry.md) for more details.

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* Show the contents of all registries:

  ```console
  # nix registry list
  user   flake:dwarffs github:edolstra/dwarffs/d181d714fd36eb06f4992a1997cd5601e26db8f5
  system flake:nixpkgs path:/nix/store/fxl9mrm5xvzam0lxi9ygdmksskx4qq8s-source?lastModified=1605220118&narHash=sha256-Und10ixH1WuW0XHYMxxuHRohKYb45R%2fT8CwZuLd2D2Q=&rev=3090c65041104931adda7625d37fa874b2b5c124
  global flake:blender-bin github:edolstra/nix-warez?dir=blender
  global flake:dwarffs github:edolstra/dwarffs
  …
  ```

# Description

This command displays the contents of all registries on standard
output. Each line represents one registry entry in the format *type*
*from* *to*, where *type* denotes the registry containing the entry:

* `flags`: entries specified on the command line using `--override-flake`.
* `user`: the user registry.
* `system`: the system registry.
* `global`: the global registry.

See the [`nix registry` manual page](./nix3-registry.md) for more details.
