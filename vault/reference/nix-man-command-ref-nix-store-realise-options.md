---
source: cairns/nix-man-command-ref-nix-store-realise-options.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-realise-options

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/realise.md: Options -- - `--dry-run` Print on standard error a description of what packages would be built or downloaded, without actually performing the operation.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/realise.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/realise.html

# Options

- `--dry-run`

  Print on standard error a description of what packages would be
  built or downloaded, without actually performing the operation.

- `--ignore-unknown`

  If a non-derivation path does not have a substitute, then silently
  ignore it.

- `--check`

  This option allows you to check whether a derivation is
  deterministic. It rebuilds the specified derivation and checks
  whether the result is bitwise-identical with the existing outputs,
  printing an error if that’s not the case. The outputs of the
  specified derivation must already exist. When used with `-K`, if an
  output path is not identical to the corresponding output from the
  previous build, the new output path is left in
  `/nix/store/name.check.`

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
