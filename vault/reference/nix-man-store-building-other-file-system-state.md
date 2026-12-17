---
source: cairns/nix-man-store-building-other-file-system-state.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-building-other-file-system-state

> nix 2.35.6+jobserver (live) manual, store/building.md: Other file system state -- - The current working directory of the builder process will be a fresh temporary directory.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/building.md`
url: https://nix.dev/manual/nix/latest/store/building.html

### Other file system state

- The current working directory of the builder process will be a fresh temporary directory.
  It is initially empty when the process starts except for a few input files:

  - If [`__structuredAttrs`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-structuredAttrs) is enabled: `.attrs.json` (the derivation attributes as JSON) and `.attrs.sh` (a Bash-compatible rendering of the same).
    The environment variables `NIX_ATTRS_JSON_FILE` and `NIX_ATTRS_SH_FILE` point to these files, respectively.

  - If [`passAsFile`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-passAsFile) is used (only without `__structuredAttrs`): for each attribute name listed, a file `.attr-<hash>` where `<hash>` is the [Nix32](https://nix.dev/manual/nix/latest/protocols/nix32.html)-encoded SHA-256 hash of the attribute name.
    The environment variable `<name>Path` points to the file containing the attribute's value.

  In sandboxed builds, this directory is at a deterministic path inside the sandbox (controlled by the [`sandbox-build-dir`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-sandbox-build-dir) setting, default `/build`).
  See also the per-store [`build-dir`](https://nix.dev/manual/nix/latest/store/types/local-store.html#store-local-store-build-dir) setting for the host-side location.

- Basic device nodes for essential operations (null device, random number generation, standard streams as a pseudo terminal)

  (A pseudo terminal would not be strictly necessary since the standard streams are passively logging, not there to facilitate interaction.
  But it is still useful to entice programs to do nicer logging with e.g. colors etc.)

- On Linux: Process information via `/proc`

- Minimal user and group identity information

- A loopback-only network configuration with hostname set to `localhost`

> **Note**
>
> Fixed-output derivations have access to additional operating system state to facilitate communication with the outside world, such as network name resolution and TLS certificate verification.
> This is necessary because these derivations are allowed to access the network, unlike regular derivations which are fully sandboxed.

## Related cairns

- [[nix-reference]]
