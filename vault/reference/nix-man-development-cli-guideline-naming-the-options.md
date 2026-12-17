---
source: cairns/nix-man-development-cli-guideline-naming-the-options.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-cli-guideline-naming-the-options

> nix 2.35.6+jobserver (live) manual, development/cli-guideline.md: Naming the `OPTIONS` -- The only naming convention - apart from the ones mentioned in Naming the `COMMANDS` section is how flags are named.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/cli-guideline.md`
url: https://nix.dev/manual/nix/latest/development/cli-guideline.html

## Naming the `OPTIONS`

The only naming convention - apart from the ones mentioned in Naming the
`COMMANDS` section is how flags are named.

Flags are a type of `OPTION` that represent an option that can be turned ON of
OFF. We can say **flags are boolean type of** `**OPTION**`.

Here are few examples of flag `OPTIONS`:

- `--colors` vs. `--no-colors` (showing colors in the output)
- `--emojis` vs. `--no-emojis` (showing emojis in the output)

## Related cairns

- [[nix-reference]]
