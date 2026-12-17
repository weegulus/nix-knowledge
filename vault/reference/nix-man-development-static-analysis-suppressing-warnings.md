---
source: cairns/nix-man-development-static-analysis-suppressing-warnings.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-static-analysis-suppressing-warnings

> nix 2.35.6+jobserver (live) manual, development/static-analysis.md: Suppressing warnings -- If a warning is a false positive, you can suppress it in several ways: 1.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/static-analysis.md`
url: https://nix.dev/manual/nix/latest/development/static-analysis.html

### Suppressing warnings

If a warning is a false positive, you can suppress it in several ways:

1. **Inline suppression** (preferred for specific cases):
   ```cpp
   // NOLINTBEGIN(bugprone-some-check)
   ... code ...
   // NOLINTEND(bugprone-some-check)
   ```
   Or for a single line:
   ```cpp
   int x = something(); // NOLINT(bugprone-some-check)
   ```

2. **Configuration file** (for project-wide suppression):
   Add the check to the disabled list in `.clang-tidy`:
   ```yaml
   Checks:
     - -bugprone-some-check  # Reason for disabling
   ```

3. **Check options** (for configuring check behavior):
   ```yaml
   CheckOptions:
     bugprone-reserved-identifier.AllowedIdentifiers: '__some_identifier'
   ```

## Related cairns

- [[nix-reference]]
