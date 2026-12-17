---
source: cairns/nix-man-command-ref-nix-env-upgrade-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-upgrade-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/upgrade.md: Description -- The upgrade operation creates a new user environment, based on the current generation of the active profile, in which all store paths are replaced for which...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/upgrade.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/upgrade.html

# Description

The upgrade operation creates a new user environment, based on the
current generation of the active profile, in which all store paths are
replaced for which there are newer versions in the set of paths
described by *args*. Paths for which there are no newer versions are
left untouched; this is not an error. It is also not an error if an
element of *args* matches no installed derivations.

For a description of how *args* is mapped to a set of store paths, see
[`--install`](./install.md). If *args* describes multiple
store paths with the same symbolic name, only the one with the highest
version is installed.

## Related cairns

- [[nix-reference]]
