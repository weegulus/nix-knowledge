---
source: cairns/nix-man-development-static-analysis-adding-new-checks.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-static-analysis-adding-new-checks

> nix 2.35.6+jobserver (live) manual, development/static-analysis.md: Adding new checks -- To enable additional checks: 1.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/static-analysis.md`
url: https://nix.dev/manual/nix/latest/development/static-analysis.html

### Adding new checks

To enable additional checks:

1. Edit `nix-meson-build-support/common/clang-tidy/.clang-tidy`
2. Add the check to the `Checks` list
3. Run clang-tidy locally to see the impact
4. Fix any new warnings or disable specific sub-checks if needed

## Related cairns

- [[nix-reference]]
