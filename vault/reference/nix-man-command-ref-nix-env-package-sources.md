---
source: cairns/nix-man-command-ref-nix-env-package-sources.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-package-sources

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env.md: Package sources -- `nix-env` can obtain packages from multiple sources: - An attribute set of derivations from: - The default Nix expression (by default) - A Nix file, specifie...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env.html

# Package sources

`nix-env` can obtain packages from multiple sources:

- An attribute set of derivations from:
  - The [default Nix expression](https://nix.dev/manual/nix/latest/command-ref/files/default-nix-expression.html) (by default)
  - A Nix file, specified via `--file`
  - A [profile](https://nix.dev/manual/nix/latest/command-ref/files/profiles.html), specified via `--from-profile`
  - A Nix expression that is a function which takes default expression as argument, specified via `--from-expression`
- A [store path](https://nix.dev/manual/nix/latest/store/store-path.html)

## Related cairns

- [[nix-reference]]
