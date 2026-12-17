---
source: cairns/nixpkgs-man-build-helpers-special-buildenv-single-file-outputs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-buildenv-single-file-outputs

> nixpkgs manual, build-helpers/special/buildenv.section.md: Single-file outputs -- When an output path provides a single file instead of a directory, it inherently cannot merge into the result layout.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/buildenv.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-buildEnv-singleFileOutputs

### Single-file outputs {#ssec-buildEnv-singleFileOutputs}

When an output path provides a single file instead of a directory, it inherently cannot merge into the result layout.
All discoverable packages should configure their `meta.outputsToInstall` correctly, so that single-file outputs won't be installed into a profile.

Set `ignoreSingleFileOutputs` to `true` to drop all single-file output paths silently.
This option is useful when the specified paths contain the output paths of package tests.

## Related cairns

- [[nix-reference]]
