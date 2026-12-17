+++
name = "nix-lib-systems-platforms-select"
description = "lib.systems.platforms.select -- included in the platform in order to further elaborate it."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-platforms-select"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.platforms.select

source: https://noogle.dev/f/lib/systems/platforms/select/ (fetched 2026-12-08T03:51:47Z, noogle's nixpkgs master, not the pin this reference was generated from)

### select

## lib.systems.platforms.select

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

included in the platform in order to further elaborate it.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
select =
    platform:
    # ARM
    if platform.isAarch32 then
      let
        version = platform.parsed.cpu.version or null;
      in
      if version == null then
        { }
      else if lib.versionOlder version "6" then
        armv5tel-multiplatform
      else if lib.versionOlder version "7" then
        raspberrypi
      else
        armv7l-hf-multiplatform

    else if platform.isAarch64 then
      if platform.isDarwin then apple-m1 else aarch64-multiplatform

    else if platform.isLoongArch64 then
      loongarch64-multiplatform

    else if platform.parsed.cpu == lib.systems.parse.cpuTypes.mipsel then
      (import ./examples.nix { inherit lib; }).mipsel-linux-gnu

    else
      { };

```
