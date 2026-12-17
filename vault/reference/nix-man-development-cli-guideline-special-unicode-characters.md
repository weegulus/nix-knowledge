---
source: cairns/nix-man-development-cli-guideline-special-unicode-characters.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-cli-guideline-special-unicode-characters

> nix 2.35.6+jobserver (live) manual, development/cli-guideline.md: Special (Unicode) characters -- Most of the terminal have good support for Unicode characters and you should use them in your output by default.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/cli-guideline.md`
url: https://nix.dev/manual/nix/latest/development/cli-guideline.html

## Special (Unicode) characters

Most of the terminal have good support for Unicode characters and you should
use them in your output by default. But always have a backup solution that is
implemented only with ASCII characters and will be used when `--ascii` option
is going to be passed in. Please make sure that you test your output also
without Unicode characters

More they showing all the different Unicode characters it is important to
**establish common set of characters** that we use for certain situations.

## Related cairns

- [[nix-reference]]
