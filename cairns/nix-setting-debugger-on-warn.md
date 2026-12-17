+++
name = "nix-setting-debugger-on-warn"
description = "nix.conf setting debugger-on-warn -- If set to true and the `--debugger` flag is given, `builtins.warn` will enter the debugger like `builtins.break`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-debugger-on-warn"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: debugger-on-warn

`debugger-on-warn = ...` in nix.conf, `--debugger-on-warn` / `--option debugger-on-warn ...` on the command line.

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to true and the `--debugger` flag is given, [`builtins.warn`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-warn)
will enter the debugger like [`builtins.break`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-break).

This is useful for debugging warnings in third-party Nix code.

Use [`debugger-on-trace`](#conf-debugger-on-trace) to also enter the debugger on legacy warnings that are logged with [`builtins.trace`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-trace).

## doc (determinate 3.24.5-main.59ec5e4)

If set to true and the `--debugger` flag is given, [`builtins.warn`](@docroot@/language/builtins.md#builtins-warn)
enter the debugger like [`builtins.break`](@docroot@/language/builtins.md#builtins-break).

This is useful for debugging warnings in third-party Nix code.

Use [`debugger-on-trace`](#conf-debugger-on-trace) to also enter the debugger on legacy warnings that are logged with [`builtins.trace`](@docroot@/language/builtins.md#builtins-trace).
