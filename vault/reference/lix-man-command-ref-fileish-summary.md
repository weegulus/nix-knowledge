---
source: cairns/lix-man-command-ref-fileish-summary.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-command-ref-fileish-summary

> lix 2.96.0 manual, command-ref/fileish-summary.md: fileish-summary -- File-ish argument syntax summary.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/command-ref/fileish-summary.md`

<!--
  File-ish argument syntax summary.
  This file gets included into pages like nix-build.md and nix-instantiate.md, and each individual page that includes
  this also links to nix-build.md for the full explanation.
-->
- A normal filesystem path, like `/home/meow/nixfiles/default.nix`
  - Or a directory, like `/home/meow/nixfiles`, equivalent to above
- A single lookup path, like `<nixpkgs>` or `<nixos>`
- A URL to a tarball, like `https://github.com/NixOS/nixpkgs/archive/refs/heads/release-23.11.tar.gz`
- A [flakeref](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-flake.html#flake-references), introduced by the prefix `flake:`, like `flake:git+https://git.lix.systems/lix-project/lix`
- A *nixpkgs* channel tarball name, introduced by the prefix `channel:`, like `channel:nixos-unstable`.
  - This uses a hard-coded URL pattern and is *not* related to the subscribed channels managed by the [nix-channel](https://docs.lix.systems/manual/lix/stable/command-ref/nix-channel.html) command.

## Related cairns

- [[nix-reference]]
