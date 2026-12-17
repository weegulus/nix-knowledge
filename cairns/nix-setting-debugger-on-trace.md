+++
name = "nix-setting-debugger-on-trace"
description = "nix.conf setting debugger-on-trace -- If set to true and the `--debugger` flag is given, the following functions enter the debugger like `builtins.break`: * `builtins.trace` * `builtins.traceVerbose` if `trace-verbose` is set to true."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-debugger-on-trace"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: debugger-on-trace

`debugger-on-trace = ...` in nix.conf, `--debugger-on-trace` / `--option debugger-on-trace ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to true and the `--debugger` flag is given, the following functions
enter the debugger like [`builtins.break`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-break):

* [`builtins.trace`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-trace)
* [`builtins.traceVerbose`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-traceVerbose)
  if [`trace-verbose`](#conf-trace-verbose) is set to true.
* [`builtins.warn`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-warn)

This is useful for debugging warnings in third-party Nix code.

## doc (determinate 3.24.5-main.59ec5e4)

If set to true and the `--debugger` flag is given, the following functions
enter the debugger like [`builtins.break`](@docroot@/language/builtins.md#builtins-break).

* [`builtins.trace`](@docroot@/language/builtins.md#builtins-trace)
* [`builtins.traceVerbose`](@docroot@/language/builtins.md#builtins-traceVerbose)
  if [`trace-verbose`](#conf-trace-verbose) is set to true.
* [`builtins.warn`](@docroot@/language/builtins.md#builtins-warn)

This is useful for debugging warnings in third-party Nix code.

## doc (lix 2.95.4, lix 2.96.0)

If set to true and the `--debugger` flag is given,
[`builtins.trace`](https://docs.lix.systems/manual/lix/stable/language/builtins.html#builtins-trace) will
enter the debugger like
[`builtins.break`](https://docs.lix.systems/manual/lix/stable/language/builtins.html#builtins-break).

This is useful for debugging warnings in third-party Nix code.
