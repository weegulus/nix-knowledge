# Third-Party Content

Most of `cairns/` (and its rendered copy in `vault/`) is not original writing. The generated reference (tag
`nix-ref-generated`) copies or dumps text from the projects below, and that text keeps its upstream licence. The
licences here were read from each project's repository on 2026-12-17.

## Generated Reference

| cairns | what they hold | project | licence |
|---|---|---|---|
| `nix-man-*` (743), `nix-release-nix-*` (68) | manual sections and release notes, verbatim | [Nix](https://github.com/NixOS/nix) | LGPL-2.1 |
| `lix-man-*` (258), `nix-release-lix-*` (7) | manual sections and release notes, verbatim | [Lix](https://git.lix.systems/lix-project/lix) | LGPL-2.1 |
| `determinate-man-*` (55), `nix-release-determinate-*` (77) | manual sections and release notes, verbatim | [Determinate Nix](https://github.com/DeterminateSystems/nix-src) | LGPL-2.1 |
| `nixsuper-man-*` (19) | manual sections, verbatim | [Nix Super](https://github.com/privatevoid-net/nix-super) | LGPL-2.1 |
| `manix-man-*` (39), `nix-release-manix-*` (1) | manual sections and release notes, verbatim | [Manix](https://github.com/manic-systems/manix) | LGPL-2.1 |
| `nix-builtin-*`, `nix-setting-*`, `nix-xp-*`, `nix-dp-*`, `nix-cli-*`, `nix-repl-*`, `nix-store-type-*`, `nix-fetcher-*` | descriptions dumped from the binaries of the implementations above | the implementations above | LGPL-2.1 |
| `nixpkgs-man-*` (1118), `nixos-man-*` (266), `nix-release-nixos-*` (27), `nix-release-nixpkgs-*` (5) | nixpkgs and NixOS manual sections and release notes, verbatim | [nixpkgs](https://github.com/NixOS/nixpkgs) | MIT |
| `nix-lib-*` (1299) | nixpkgs `lib` documentation (nixdoc) and evaluated lib data | [nixpkgs](https://github.com/NixOS/nixpkgs) | MIT |
| `nix-pkgs-*` (682), `nix-noogle-*` (1) | pages as indexed by noogle | [noogle](https://github.com/nix-community/noogle), content from nixpkgs | MIT |

nix-dram ([dramforever/nix-dram](https://github.com/dramforever/nix-dram), no licence file in its repository) appears
only as rows in the availability tables; none of its text is copied.

The `nix-alt-*` cairns carry the generated tag but are original research summaries with a source link per claim.
They are covered by `LICENSE-NOTES`.

## Adapted Articles

The `fzakaria-*` cairns (13) condense articles by Farid Zakaria from [fzakaria.com](https://fzakaria.com). The
articles are licensed CC-BY-SA ([licence](https://github.com/fzakaria/fzakaria.com/blob/master/LICENSE)), which
allows adaptations under a later version with the same licence elements. These adaptations are offered under
CC-BY-SA-4.0 (`LICENSE-NOTES`). Each one opens with a provenance line naming fzakaria.com and cites its posts by
path; `fzakaria-blog-index` lists all 146 posts with their full URLs.

## Everything Else

The other hand-written cairns are covered by `LICENSE-NOTES` (CC-BY-SA-4.0). The code in `bin/` is covered by
`LICENSE` (MIT).
