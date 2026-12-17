+++
name = "nix-lib-debug-adderrorcontext"
description = "lib.debug.addErrorContext -- addErrorContext lib.debug.addErrorContext Primop Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-adderrorcontext", "builtins-adderrorcontext", "lib-adderrorcontext"]
related = ["nix-reference", "nix-builtin-adderrorcontext"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.addErrorContext

source: https://noogle.dev/f/lib/debug/addErrorContext/ (fetched 2026-12-08T03:31:52Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.addErrorContext`, `lib.addErrorContext`

### addErrorContext

## lib.debug.addErrorContext

Primop

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Nix manual

Takes 2 arguments

Evaluate context, which can be coerced to a string, and append it to any error or stack traces displayed while evaluating value. Then return value.

This function is useful for providing helpful context in complex Nix expressions when the evaluation of value fails. The additional context is applied when evaluating value itself fails, not when attributes or elements of value are evaluated.

If evaluating context fails as well, the error from value propagates to the caller unchanged.

For example, the module system from nixpkgs uses this to show the relevant information about the options that were evaluating when an error occurs.

```
nix-repl> addErrorContext "while evaluating foo" (throw "bar")
error:
       … while evaluating foo

       … while calling the 'throw' builtin
         at «string»:1:56:
            1| with builtins; addErrorContext "while evaluating foo" (throw "bar")
             |                                                        ^

       error: bar

```

##### Noogle detected

### Aliases

- builtins.addErrorContext
- lib.addErrorContext

Detected Type

```
addErrorContext :: String -> a -> a

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:1019`

```
static void prim_addErrorContext(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    try {
        state.forceValue(*args[1], noPos);
        v = *args[1];
    } catch (Error & e) {
        /* Rethrow `e` itself, also if evaluating the message in `args[0]`
           fails, to preserve the type of `e`. The type decides whether
           `tryEval` catches the error; see the documentation of `tryEval`,
           `throw` and `abort`. */
        try {
            NixStringContext context;
            auto message = state
                               .coerceToString(
                                   noPos,
                                   *args[0],
                                   context,
                                   "while evaluating the error message passed to builtins.addErrorContext",
                                   false,
                                   false)
                               .toOwned();
            e.addTrace(nullptr, HintFmt(message), TracePrint::Always);
        } catch (Error & contextError) {
            e.addTrace(
                std::shared_ptr<const Pos>(contextError.info().pos),
                HintFmt(
                    "while evaluating the error message passed to builtins.addErrorContext, another error occurred: %s",
                    contextError.info().msg),
                TracePrint::Always);
        }
        throw;
    }
}

```

### Implementation

The following is the current implementation of this function.

```
addErrorContext

```
