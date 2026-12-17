+++
name = "nix-setting-abort-on-warn"
description = "nix.conf setting abort-on-warn -- If set to true, `builtins.warn` throws an error when logging a warning."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-abort-on-warn"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: abort-on-warn

`abort-on-warn = ...` in nix.conf, `--abort-on-warn` / `--option abort-on-warn ...` on the command line.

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

If set to true, [`builtins.warn`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-warn) throws an error when logging a warning.

This will give you a stack trace that leads to the location of the warning.

This is useful for finding information about warnings in third-party Nix code when you can not start the interactive debugger, such as when Nix is called from a non-interactive script. See [`debugger-on-warn`](#conf-debugger-on-warn).

Currently, a stack trace can only be produced when the debugger is enabled, or when evaluation is aborted.

This option can be enabled by setting `NIX_ABORT_ON_WARN=1` in the environment.

## doc (determinate 3.24.5-main.59ec5e4)

If set to true, [`builtins.warn`](@docroot@/language/builtins.md#builtins-warn) throws an error when logging a warning.

This gives you a stack trace that leads to the location of the warning.

This is useful for finding information about warnings in third-party Nix code when you can not start the interactive debugger, such as when Nix is called from a non-interactive script. See [`debugger-on-warn`](#conf-debugger-on-warn).

Currently, a stack trace can only be produced when the debugger is enabled, or when evaluation is aborted.

This option can be enabled by setting `NIX_ABORT_ON_WARN=1` in the environment.

## doc (lix 2.95.4, lix 2.96.0)

If set to true, [`builtins.warn`](https://docs.lix.systems/manual/lix/stable/language/builtins.html#builtins-warn) will throw an error when logging a warning.
This will give you a stack trace that leads to the location of the warning.
This is useful for finding information about warnings in third-party Nix code when you can not start the interactive debugger, such as when Nix is called from a non-interactive script. See [`debugger-on-warn`](#conf-debugger-on-warn).
Currently, a stack trace can only be produced when the debugger is enabled, or when evaluation is aborted.
