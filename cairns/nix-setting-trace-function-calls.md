+++
name = "nix-setting-trace-function-calls"
description = "nix.conf setting trace-function-calls -- If set to `true`, the Nix evaluator traces every function call."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-trace-function-calls"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: trace-function-calls

`trace-function-calls = ...` in nix.conf, `--trace-function-calls` / `--option trace-function-calls ...` on the command line.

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true`, the Nix evaluator traces every function call.
Nix prints a log message at the "vomit" level for every function
entrance and function exit.

    function-trace entered undefined position at 1565795816999559622
    function-trace exited undefined position at 1565795816999581277
    function-trace entered /nix/store/.../example.nix:226:41 at 1565795253249935150
    function-trace exited /nix/store/.../example.nix:226:41 at 1565795253249941684

The `undefined position` means the function call is a builtin.

Use the `contrib/stack-collapse.py` script distributed with the Nix
source code to convert the trace logs in to a format suitable for
`flamegraph.pl`.

## doc (lix 2.95.4, lix 2.96.0)

If set to `true`, the Nix evaluator will trace every function call.
Nix will print a log message at the "vomit" level for every function
entrance and function exit.

    function-trace entered undefined position at 1565795816999559622
    function-trace exited undefined position at 1565795816999581277
    function-trace entered /nix/store/.../example.nix:226:41 at 1565795253249935150
    function-trace exited /nix/store/.../example.nix:226:41 at 1565795253249941684

The `undefined position` means the function call is a builtin.

Use the `contrib/stack-collapse.py` script distributed with the Nix
source code to convert the trace logs in to a format suitable for
`flamegraph.pl`.
