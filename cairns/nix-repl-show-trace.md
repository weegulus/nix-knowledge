+++
name = "nix-repl-show-trace"
description = "nix repl :show-trace, :st -- Show current trace"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-repl", "show-trace", "st"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix repl :st

names: `:show-trace`, `:st`

| implementation | help line |
|---|---|
| nix 2.35.6+jobserver (live) | `:st` -- Show current trace [Debug mode commands]; `:st <idx>` -- Change to another trace in the stack [Debug mode commands] |
| nix 2.36.0 | `:st` -- Show current trace [Debug mode commands]; `:st <idx>` -- Change to another trace in the stack [Debug mode commands] |
| determinate 3.24.5-main.59ec5e4 | `:st` -- Show current trace [Debug mode commands]; `:st <idx>` -- Change to another trace in the stack [Debug mode commands] |
| lix 2.95.4 | `:st, :show-trace [integer index]` -- Show current trace. If an integer is provided, this switches to that stack beforehand. [Debug mode commands] |
| lix 2.96.0 | `:st, :show-trace [integer index]` -- Show current trace. If an integer is provided, this switches to that stack beforehand. If the integer has an explicit + or - sign, it is treated as relative to the current stack index. [Debug mode commands] |
| manix 2.37.0pre-5cc4538 | `:st` -- Show current trace [Debug mode commands]; `:st <idx>` -- Change to another trace in the stack [Debug mode commands] |
| nixdram 2.36.0-4 | `:st` -- Show current trace [Debug mode commands]; `:st <idx>` -- Change to another trace in the stack [Debug mode commands] |
| nixsuper 2.35.0pre-b327961 | `:st` -- Show current trace [Debug mode commands]; `:st <idx>` -- Change to another trace in the stack [Debug mode commands] |
