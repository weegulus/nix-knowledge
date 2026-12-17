+++
name = "nix-lib-debug-trace"
description = "lib.debug.trace -- trace lib.debug.trace Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Evaluate e1 and print its abstract syntax representation on standard error."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-trace", "builtins-trace", "lib-trace"]
related = ["nix-reference", "nix-builtin-trace"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.trace

source: https://noogle.dev/f/lib/debug/trace/ (fetched 2026-12-08T03:31:58Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.trace`, `lib.trace`

### trace

## lib.debug.trace

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Evaluate e1 and print its abstract syntax representation on standard error. Then return e2. This function is useful for debugging.

If the `debugger-on-trace` option is set to `true` and the `--debugger` flag is given, the interactive debugger is started when `trace` is called (like `break`).

##### Noogle detected

### Aliases

- builtins.trace
- lib.trace

Detected Type

```
trace :: a -> b -> b

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:1324`

```
static void prim_trace(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    if (args[0]->type() == nString)
        printError("trace: %1%", args[0]->string_view());
    else
        printError("trace: %1%", ValuePrinter(state, *args[0]));
    if (state.settings.builtinsTraceDebugger) {
        state.runDebugRepl(nullptr);
    }
    state.forceValue(*args[1], noPos);
    v = *args[1];
}

```

### Implementation

The following is the current implementation of this function.

```
trace

```
