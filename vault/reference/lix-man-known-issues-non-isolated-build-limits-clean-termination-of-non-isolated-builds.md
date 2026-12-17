---
source: cairns/lix-man-known-issues-non-isolated-build-limits-clean-termination-of-non-isolated-builds.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-known-issues-non-isolated-build-limits-clean-termination-of-non-isolated-builds

> lix 2.96.0 manual, known-issues/non-isolated-build-limits.md: Clean termination of non-isolated builds -- Non-isolated builds may not terminate cleanly in all cases due to limitations in Lix's process management.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/known-issues/non-isolated-build-limits.md`

## Clean termination of non-isolated builds

Non-isolated builds may not terminate cleanly in all cases due to limitations in Lix's process management.

This occurs when a build keeps the build log file descriptor open past the end of the actual build. A common cause of this are background tasks that aren't properly terminated before the main build process exits, for example: HTTP servers run as part of a test suite.

See [issue #1018](https://git.lix.systems/lix-project/lix/issues/1018) for an example.

The only solution is to manually terminate leftover processes in your derivation, including during failure scenarios.

## Related cairns

- [[nix-reference]]
