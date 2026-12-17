+++
name = "nix-setting-ignore-try"
description = "nix.conf setting ignore-try -- If set to true, ignore exceptions inside 'tryEval' calls when evaluating Nix expressions in debug mode (using the --debugger flag)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-ignore-try"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: ignore-try

`ignore-try = ...` in nix.conf, `--ignore-try` / `--option ignore-try ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `true` |  |
| lix 2.96.0 | yes | `true` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to true, ignore exceptions inside 'tryEval' calls when evaluating Nix expressions in
debug mode (using the --debugger flag). By default the debugger pauses on all exceptions.

## doc (determinate 3.24.5-main.59ec5e4)

If set to true, ignore exceptions inside 'tryEval' calls when evaluating Nix expressions in
debug mode (using the --debugger flag). By default, the debugger pauses on all exceptions.

## doc (lix 2.95.4, lix 2.96.0)

If set to true, ignore exceptions inside 'tryEval' calls when evaluating nix expressions in
debug mode (using the --debugger flag). By default the debugger will pause on all exceptions.
