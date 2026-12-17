+++
name = "nix-setting-system"
description = "nix.conf setting system -- The system type of the current Nix installation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-system"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: system

`system = ...` in nix.conf, `--system` / `--option system ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"x86_64-linux"` |  |
| nix 2.36.0 | yes | `"x86_64-linux"` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `"x86_64-linux"` |  |
| lix 2.95.4 | yes | `"x86_64-linux"` |  |
| lix 2.96.0 | yes | `"x86_64-linux"` |  |
| manix 2.37.0pre-5cc4538 | yes | `"x86_64-linux"` |  |
| nixdram 2.36.0-4 | yes | `"x86_64-linux"` |  |
| nixsuper 2.35.0pre-b327961 | yes | `"x86_64-linux"` |  |

## doc (nix 2.35.6+jobserver (live), nixsuper 2.35.0pre-b327961)

The system type of the current Nix installation.
Nix only builds a given [store derivation](https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation) locally when its `system` attribute equals any of the values specified here or in [`extra-platforms`](#conf-extra-platforms).

The default value is set when Nix itself is compiled for the system it will run on.
The following system types are widely used, as Nix is actively supported on these platforms:

- `x86_64-linux`
- `x86_64-darwin`
- `i686-linux`
- `aarch64-linux`
- `aarch64-darwin`
- `armv6l-linux`
- `armv7l-linux`

In general, you do not have to modify this setting.
While you can force Nix to run a Darwin-specific `builder` executable on a Linux machine, the result would obviously be wrong.

This value is available in the Nix language as
[`builtins.currentSystem`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-currentSystem)
if the
[`eval-system`](#conf-eval-system)
configuration option is set as the empty string.

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

The system type of the current Nix installation.
Nix only builds a given [store derivation](https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation) locally when its `system` attribute equals any of the values specified here or in [`extra-platforms`](#conf-extra-platforms).

The default value is set when Nix itself is compiled for the system it will run on.
The following system types are widely used, as Nix is actively supported on these platforms:

- `x86_64-linux`
- `x86_64-darwin` (only via Rosetta 2)
- `i686-linux`
- `aarch64-linux`
- `aarch64-darwin`
- `armv6l-linux`
- `armv7l-linux`

In general, you do not have to modify this setting.
While you can force Nix to run a Darwin-specific `builder` executable on a Linux machine, the result would obviously be wrong.

This value is available in the Nix language as
[`builtins.currentSystem`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-currentSystem)
if the
[`eval-system`](#conf-eval-system)
configuration option is set as the empty string.

## doc (determinate 3.24.5-main.59ec5e4)

The system type of the current Nix installation.
Nix only builds a given [store derivation](@docroot@/glossary.md#gloss-store-derivation) locally when its `system` attribute equals any of the values specified here or in [`extra-platforms`](#conf-extra-platforms).

The default value is set when Nix itself is compiled for the system it will run on.
The following system types are widely used, as Nix is actively supported on these platforms:

- `x86_64-linux`
- `aarch64-linux`
- `aarch64-darwin`

In general, you do not have to modify this setting.
While you can force Nix to run a Darwin-specific `builder` executable on a Linux machine, the result would obviously be wrong.

This value is available in the Nix language as
[`builtins.currentSystem`](@docroot@/language/builtins.md#builtins-currentSystem)
if the
[`eval-system`](#conf-eval-system)
configuration option is set as the empty string.

## doc (lix 2.95.4, lix 2.96.0)

The system type of the current Lix installation.
Lix will only build a given [derivation](https://docs.lix.systems/manual/lix/stable/language/derivations.html) locally when its `system` attribute equals any of the values specified here or in [`extra-platforms`](#conf-extra-platforms).

The default value is set when Lix itself is compiled for the system it will run on.
The following system types are widely used, as [Lix is actively supported on these platforms](https://docs.lix.systems/manual/lix/stable/contributing/hacking.html#platforms):

- `x86_64-linux`
- `x86_64-darwin`
- `i686-linux`
- `aarch64-linux`
- `aarch64-darwin`
- `armv6l-linux`
- `armv7l-linux`

In general, you do not have to modify this setting.
While you can force Lix to run a Darwin-specific `builder` executable on a Linux machine, the result would obviously be wrong.

This value is available in the Nix language as
[`builtins.currentSystem`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-currentSystem)
if the
[`eval-system`](#conf-eval-system)
configuration option is set as the empty string.
