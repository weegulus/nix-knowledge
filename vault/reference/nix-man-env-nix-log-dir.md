---
source: cairns/nix-man-env-nix-log-dir.md
tags: [nix-ref-generated, nix-ref-manual, env-nix-log-dir]
type: reference
status: active
verified: 2026-12-08
---

> nix 2.35.6+jobserver (live) environment variable NIX_LOG_DIR -- Overrides the location of the Nix log directory.

# env: NIX_LOG_DIR

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-NIX_LOG_DIR">[`NIX_LOG_DIR`](#env-NIX_LOG_DIR)</span>

  Overrides the location of the Nix log directory.
  On Unix, the default is `/nix/var/log/nix`, set at compile time by the `log-dir` build option.
  On Windows, there is no compile-time setting; the default is `%PROGRAMDATA%\nix\log`, determined at runtime using the [`%PROGRAMDATA%` Known Folder](#known-folders).

  The [Local Store], [Local Daemon Store], and [Experimental SSH Store with filesystem mounted] have per-store settings that override this.

## Related cairns

- [[nix-reference]]
