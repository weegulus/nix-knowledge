+++
name = "nix-setting-extra-platforms"
description = "nix.conf setting extra-platforms -- System types of executables that can be run on this machine."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-extra-platforms"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: extra-platforms

`extra-platforms = ...` in nix.conf, `--extra-platforms` / `--option extra-platforms ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `(machine dependent)` |  |
| nix 2.36.0 | yes | `(machine dependent)` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `(machine dependent)` |  |
| lix 2.95.4 | yes | `["i686-linux", "x86_64-v1-linux", "x86_64-v2-linux", "x86_64-v3-linux"]` |  |
| lix 2.96.0 | yes | `["i686-linux", "x86_64-v1-linux", "x86_64-v2-linux", "x86_64-v3-linux"]` |  |
| manix 2.37.0pre-5cc4538 | yes | `(machine dependent)` |  |
| nixdram 2.36.0-4 | yes | `(machine dependent)` |  |
| nixsuper 2.35.0pre-b327961 | yes | `(machine dependent)` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

System types of executables that can be run on this machine.

Nix only builds a given [store derivation](https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation) locally when its `system` attribute equals any of the values specified here or in the [`system` option](#conf-system).

Setting this can be useful to build derivations locally on compatible machines:
- `i686-linux` executables can be run on `x86_64-linux` machines (set by default)
- `x86_64-darwin` executables can be run on macOS `aarch64-darwin` with Rosetta 2 (set by default where applicable)
- `armv6` and `armv5tel` executables can be run on `armv7`
- some `aarch64` machines can also natively run 32-bit ARM code
- `qemu-user` may be used to support non-native platforms (though this
may be slow and buggy)

Build systems usually detect the target platform to be the current physical system and therefore produce machine code incompatible with what may be intended in the derivation.
You should design your derivation's `builder` accordingly and cross-check the results when using this option against natively-built versions of your derivation.

## doc (lix 2.95.4, lix 2.96.0)

System types of executables that can be run on this machine.

Lix will only build a given [derivation](https://docs.lix.systems/manual/lix/stable/language/derivations.html) locally when its `system` attribute equals any of the values specified here or in the [`system` option](#conf-system).

Setting this can be useful to build derivations locally on compatible machines:
- `i686-linux` executables can be run on `x86_64-linux` machines (set by default)
- `x86_64-darwin` executables can be run on macOS `aarch64-darwin` with Rosetta 2 (set by default where applicable)
- `armv6` and `armv5tel` executables can be run on `armv7`
- some `aarch64` machines can also natively run 32-bit ARM code
- `qemu-user` may be used to support non-native platforms (though this
may be slow and buggy)

Build systems will usually detect the target platform to be the current physical system and therefore produce machine code incompatible with what may be intended in the derivation.
You should design your derivation's `builder` accordingly and cross-check the results when using this option against natively-built versions of your derivation.
