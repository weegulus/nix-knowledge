+++
name = "nix-setting-system-features"
description = "nix.conf setting system-features -- A set of system “features” supported by this machine."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-system-features"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: system-features

`system-features = ...` in nix.conf, `--system-features` / `--option system-features ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `(machine dependent)` |  |
| nix 2.36.0 | yes | `(machine dependent)` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `(machine dependent)` |  |
| lix 2.95.4 | yes | `["benchmark", "big-parallel", "kvm", "nixos-test", "uid-range"]` |  |
| lix 2.96.0 | yes | `["benchmark", "big-parallel", "kvm", "nixos-test", "uid-range"]` |  |
| manix 2.37.0pre-5cc4538 | yes | `(machine dependent)` |  |
| nixdram 2.36.0-4 | yes | `(machine dependent)` |  |
| nixsuper 2.35.0pre-b327961 | yes | `(machine dependent)` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A set of system “features” supported by this machine.

This complements the [`system`](#conf-system) and [`extra-platforms`](#conf-extra-platforms) configuration options and the corresponding [`system`](https://nix.dev/manual/nix/latest/language/derivations.html#attr-system) attribute on derivations.

A derivation can require system features in the [`requiredSystemFeatures` attribute](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-requiredSystemFeatures), and the machine to build the derivation must have them.

System features are user-defined, but Nix sets the following defaults:

- `apple-virt`

  Included on Darwin if virtualization is available.

- `kvm`

  Included on Linux if `/dev/kvm` is accessible.

- `nixos-test`, `benchmark`, `big-parallel`

  These historical pseudo-features are always enabled for backwards compatibility, as they are used in Nixpkgs to route Hydra builds to specific machines.

- `ca-derivations`

  Included by default if the [`ca-derivations` experimental feature](https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-ca-derivations) is enabled.

  This system feature is implicitly required by derivations with the [`__contentAddressed` attribute](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-__contentAddressed).

- `recursive-nix`

  Included by default if the [`recursive-nix` experimental feature](https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-recursive-nix) is enabled.

- `uid-range`

  On Linux, Nix can run builds in a user namespace where they run as root (UID 0) and have 65,536 UIDs available.
  This is primarily useful for running containers such as `systemd-nspawn` inside a Nix build. For an example, see [`tests/systemd-nspawn/nix`][nspawn].

  [nspawn]: https://github.com/NixOS/nix/blob/67bcb99700a0da1395fa063d7c6586740b304598/tests/systemd-nspawn.nix

  Included by default on Linux if the [`auto-allocate-uids`](#conf-auto-allocate-uids) setting is enabled.

## doc (lix 2.95.4, lix 2.96.0)

A set of system “features” supported by this machine, e.g. `kvm`.
Derivations can express a dependency on such features through the
derivation attribute `requiredSystemFeatures`. For example, the
attribute

    requiredSystemFeatures = [ "kvm" ];

ensures that the derivation can only be built on a machine with the
`kvm` feature.

This setting by default includes `kvm` if `/dev/kvm` is accessible,
`apple-virt` if hardware virtualization is available on macOS,
and the pseudo-features `nixos-test`, `benchmark` and `big-parallel`
that are used in Nixpkgs to route builds to specific machines.
