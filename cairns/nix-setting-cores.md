+++
name = "nix-setting-cores"
description = "nix.conf setting cores -- Sets the value of the `NIX_BUILD_CORES` environment variable in the invocation of the `builder` executable of a derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-cores", "build-cores"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: cores

`cores = ...` in nix.conf, `--cores` / `--option cores ...` on the command line.

aliases: `build-cores`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `0` |  |
| nix 2.36.0 | yes | `0` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `0` |  |
| lix 2.95.4 | yes | `16` |  |
| lix 2.96.0 | yes | `16` |  |
| manix 2.37.0pre-5cc4538 | yes | `0` |  |
| nixdram 2.36.0-4 | yes | `0` |  |
| nixsuper 2.35.0pre-b327961 | yes | `0` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Sets the value of the `NIX_BUILD_CORES` environment variable in the [invocation of the `builder` executable](https://nix.dev/manual/nix/latest/store/building.html#env-vars) of a derivation.
The `builder` executable can use this variable to control its own maximum amount of parallelism.

<!--
FIXME(@fricklerhandwerk): I don't think this should even be mentioned here.
A very generic example using `derivation` and `xargs` may be more appropriate to explain the mechanism.
Using `mkDerivation` as an example requires being aware of that there are multiple independent layers that are completely opaque here.
-->
For instance, in Nixpkgs, if the attribute `enableParallelBuilding` for the `mkDerivation` build helper is set to `true`, it passes the `-j${NIX_BUILD_CORES}` flag to GNU Make.

If set to `0`, nix will detect the number of CPU cores and pass this number via `NIX_BUILD_CORES`.

> **Note**
>
> The number of parallel local Nix build jobs is independently controlled with the [`max-jobs`](#conf-max-jobs) setting.

## doc (lix 2.95.4, lix 2.96.0)

Sets the value of the `NIX_BUILD_CORES` environment variable in the
invocation of builders. Builders can use this variable at their
discretion to control the maximum amount of parallelism. For
instance, in Nixpkgs, if the derivation attribute
`enableParallelBuilding` is set to `true`, the builder passes the
`-jN` flag to GNU Make. It can be overridden using the `--cores`
command line switch and defaults to `1`. The value `0` means that
the builder should use all available CPU cores in the system.
