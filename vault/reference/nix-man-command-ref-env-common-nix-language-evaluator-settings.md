---
source: cairns/nix-man-command-ref-env-common-nix-language-evaluator-settings.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-env-common-nix-language-evaluator-settings

> nix 2.35.6+jobserver (live) manual, command-ref/env-common.md: Nix language evaluator settings -- - <span id="env-NIX_SHOW_STATS">`NIX_SHOW_STATS`</span> If set to `1`, Nix will print some evaluation statistics, such as the number of values allocated.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`
url: https://nix.dev/manual/nix/latest/command-ref/env-common.html

## Nix language evaluator settings

- <span id="env-NIX_SHOW_STATS">[`NIX_SHOW_STATS`](#env-NIX_SHOW_STATS)</span>

  If set to `1`, Nix will print some evaluation statistics, such as
  the number of values allocated.

- <span id="env-NIX_COUNT_CALLS">[`NIX_COUNT_CALLS`](#env-NIX_COUNT_CALLS)</span>

  If set to `1`, Nix will print how often functions were called during
  Nix expression evaluation. This is useful for profiling your Nix
  expressions.

- <span id="env-GC_INITIAL_HEAP_SIZE">[`GC_INITIAL_HEAP_SIZE`](#env-GC_INITIAL_HEAP_SIZE)</span>

  If Nix has been configured to use the Boehm garbage collector, this
  variable sets the initial size of the heap in bytes. It defaults to
  384 MiB. Setting it to a low value reduces memory consumption, but
  will increase runtime due to the overhead of garbage collection.

- <span id="env-NIX_PATH">[`NIX_PATH`](#env-NIX_PATH)</span>

  A colon-separated list of search path entries used to resolve [lookup paths](https://nix.dev/manual/nix/latest/language/constructs/lookup-path.html).

  This environment variable overrides the value of the [`nix-path` configuration setting](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-nix-path).

  It can be extended using the [`-I` option](https://nix.dev/manual/nix/latest/command-ref/opt-common.html#opt-I).

  > **Example**
  >
  > ```bash
  > $ export NIX_PATH=/home/eelco/Dev:nixos-config=/etc/nixos
  > ```

  If `NIX_PATH` is set to an empty string, resolving search paths will always fail.

  > **Example**
  >
  > ```bash
  > $ NIX_PATH= nix-instantiate --eval '<nixpkgs>'
  > error: file 'nixpkgs' was not found in the Nix search path (add it using $NIX_PATH or -I)
  > ```

## Related cairns

- [[nix-reference]]
