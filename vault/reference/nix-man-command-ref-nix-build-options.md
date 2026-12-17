---
source: cairns/nix-man-command-ref-nix-build-options.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-build-options

> nix 2.35.6+jobserver (live) manual, command-ref/nix-build.md: Options -- All options not listed here are passed to `nix-store --realise`, except for `--arg` and `--attr` / `-A` which are passed to `nix-instantiate`.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-build.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-build.html

# Options

All options not listed here are passed to
[`nix-store --realise`](./nix-store/realise.md),
except for `--arg` and `--attr` / `-A` which are passed to [`nix-instantiate`](./nix-instantiate.md).

- <span id="opt-no-out-link">[`--no-out-link`](#opt-no-out-link)<span>

  Do not create a symlink to the output path. Note that as a result
  the output does not become a root of the garbage collector, and so
  might be deleted by `nix-store --gc`.

- <span id="opt-dry-run">[`--dry-run`](#opt-dry-run)</span>

  Show what store paths would be built or downloaded.

- <span id="opt-out-link">[`--out-link`](#opt-out-link)</span> / `-o` *outlink*

  Change the name of the symlink to the output path created from
  `result` to *outlink*.

{{#include ./status-build-failure.md}}

{{#include ./opt-common.md}}

{{#include ./env-common.md}}

## Related cairns

- [[nix-reference]]
