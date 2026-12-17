---
source: cairns/manix-man-store-derivation-index-options.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-store-derivation-index-options

> manix 2.37.0pre-5cc4538 manual, store/derivation/index.md: Options -- Derivations carry a number of *options* influencing how they are built and scheduled.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/derivation/index.md`

### Options {#options}

Derivations carry a number of *options* influencing how they are built and scheduled.
Historically, these were encoded with specially-named [environment variables](#env) or [structured attributes](#structured-attrs); they are, however, fields of the derivation in their own right.

Options that apply to individual outputs — [output checks](outputs/index.md#output-checks) and [reference scanning](outputs/index.md#reference-scanning) — are documented with [derivation outputs](outputs/index.md).
The remaining options apply to the derivation as a whole:

- [*export references graph*]{#export-references-graph}:
  A map from file names to sets of [deriving paths][deriving path].
  For each entry, the *references graph* of the given store objects — each store object in their [closure], along with its references — is made available to the builder:
  as a file of the given name in the build directory (in the textual format understood by [`nix-store --register-validity`](https://nix.dev/manual/nix/latest/command-ref/nix-store/register-validity.html), with the deriver fields left empty and no hashes),
  or, with [structured attributes](#structured-attrs), under the given key in the JSON attributes file (as a list of store object infos).
  <!-- TODO: link a schema for the structured-attributes list-of-store-object-infos format. It cannot simply link the store object info JSON schema, because this format is frozen (it is part of the derivation semantics, consumed by existing builders) and differs slightly from that evolving format. -->


  This lets a builder do something with the closure of its inputs.

  > **Usage note**
  >
  > Examples of builders using this include the builders in NixOS that generate the initial ramdisk for booting Linux (a `cpio` archive containing the closure of the boot script)
  > and the ISO-9660 image for the installation CD (which is populated with a Nix store containing the closure of a bootable NixOS configuration).

- [*required system features*]{#required-system-features}:
  A set of features that Nix must have among its [`system-features`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-system-features) for the derivation to be scheduled on it, in addition to the [system](#system) type matching.

- [*prefer local build*]{#prefer-local-build}:
  A hint that the derivation is cheapest to build locally: when [distributed building is enabled](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-builders), it will, if possible, be built locally rather than forwarded to a remote machine.

- [*allow substitutes*]{#allow-substitutes}:
  Whether the derivation's outputs may be [substituted](https://nix.dev/manual/nix/latest/glossary.html#gloss-substitute).
  When disabled, the derivation is always built (locally or remotely); this is useful for derivations that are cheaper to build than to substitute.
  Nix may ignore this option via the [`always-allow-substitutes`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-always-allow-substitutes) configuration option.

  > **Note**
  >
  > When disabled, some Nix instance must be able to run the [builder](#builder) on the specified [system](#system) type, since the derivation cannot be substituted.

- [*impure environment variables*]{#impure-env-vars}:
  A set of environment variables passed from the environment of the calling user to the builder, which otherwise starts from a cleared environment.
  This is only allowed for [fixed-output derivations][fixed-output derivation], where such impurities are tolerable because (the hash of) the output is known in advance.
  It is ignored for all other derivations.

  > **Warning**
  >
  > The variables are taken from the environment of the building process itself:
  > when building via a daemon, from the daemon's environment, and only otherwise from the environment of the calling command, e.g. `nix-build`.

  If the [`configurable-impure-env` experimental feature](https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-configurable-impure-env) is enabled,
  these environment variables can also be controlled through the [`impure-env`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-impure-env) configuration option.

- Sandbox-related options:

  - [*no chroot*]{#no-chroot}:
    The derivation asks to be built without [sandboxing](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-sandbox).
    Only under certain configurations will this wish actually be respected, however.
    Nix may instead simply fail the build, rather than try to perform it without sandboxing.

  - [*additional sandbox profile*]{#additional-sandbox-profile}:
    (Darwin only) Additional sandbox profile text, granting the build extra permissions inside the sandbox.

  - [*impure host dependencies*]{#impure-host-deps}:
    (Darwin only) A set of host system paths made available inside the sandbox.

  - [*allow local networking*]{#allow-local-networking}:
    (Darwin only) Whether the build may access the local network inside the sandbox.

[closure]: https://nix.dev/manual/nix/latest/glossary.html#gloss-closure
[fixed-output derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-fixed-output-derivation

## Related cairns

- [[nix-reference]]
