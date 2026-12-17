---
source: cairns/nix-man-development-building-building-for-multiple-platforms-at-once.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-building-building-for-multiple-platforms-at-once

> nix 2.35.6+jobserver (live) manual, development/building.md: Building for multiple platforms at once -- It is useful to perform multiple cross and native builds on the same source tree, for example to ensure that better support for one platform doesn't break th...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/building.md`
url: https://nix.dev/manual/nix/latest/development/building.html

### Building for multiple platforms at once

It is useful to perform multiple cross and native builds on the same source tree,
for example to ensure that better support for one platform doesn't break the build for another.
Meson thankfully makes this very easy by confining all build products to the build directory --- one simple shares the source directory between multiple build directories, each of which contains the build for Nix to a different platform.

Here's how to do that:

1. Instruct Nixpkgs's infra where we want Meson to put its build directory

   ```bash
   mesonBuildDir=build-my-variant-name
   ```

1. Configure as usual

   ```bash
   configurePhase
   ```

3. Build as usual

   ```bash
   buildPhase
   ```

## Related cairns

- [[nix-reference]]
