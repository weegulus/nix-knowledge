---
source: cairns/nixpkgs-man-hooks-xcbuild.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-xcbuild

> nixpkgs manual, hooks/xcbuild.section.md: xcbuildHook -- Overrides the build and install phases to run the "xcbuild" command.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/xcbuild.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#xcbuildhook

# xcbuildHook {#xcbuildhook}

Overrides the build and install phases to run the "xcbuild" command. This hook is needed when a project only comes with build files for the XCode build system. You can disable this behavior by setting buildPhase and configurePhase to a custom value. xcbuildFlags controls flags passed only to xcbuild.

## Related cairns

- [[nix-reference]]
