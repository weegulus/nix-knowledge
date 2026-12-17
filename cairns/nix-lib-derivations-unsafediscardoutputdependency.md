+++
name = "nix-lib-derivations-unsafediscardoutputdependency"
description = "lib.derivations.unsafeDiscardOutputDependency -- unsafeDiscardOutputDependency lib.derivations.unsafeDiscardOutputDependency Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments s Create a copy of the given string..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-derivations-unsafediscardoutputdependency", "builtins-unsafediscardoutputdependency", "lib-unsafediscardoutputdependency"]
related = ["nix-reference", "nix-builtin-unsafediscardoutputdependency"]
status = "active"
verified = "2026-12-08"
+++

# lib.derivations.unsafeDiscardOutputDependency

source: https://noogle.dev/f/lib/derivations/unsafeDiscardOutputDependency/ (fetched 2026-12-08T03:32:25Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.unsafeDiscardOutputDependency`, `lib.unsafeDiscardOutputDependency`

### unsafeDiscardOutputDependency

## lib.derivations.unsafeDiscardOutputDependency

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

s

Create a copy of the given string where every derivation deep string context element is turned into a constant string context element.

This is the opposite of `builtins.addDrvOutputDependencies`.

This is unsafe because it allows us to "forget" store objects we would have otherwise referred to with the string context, whereas Nix normally tracks all dependencies consistently. Safe operations "grow" but never "shrink" string contexts. `builtins.addDrvOutputDependencies` in contrast is safe because "derivation deep" string context element always refers to the underlying derivation (among many more things). Replacing a constant string context element with a "derivation deep" element is a safe operation that just enlargens the string context without forgetting anything.

##### Noogle detected

### Aliases

- builtins.unsafeDiscardOutputDependency
- lib.unsafeDiscardOutputDependency

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops/context.cc:57`

```
static void prim_unsafeDiscardOutputDependency(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    NixStringContext context;
    auto s = state.coerceToString(
        noPos, *args[0], context, "while evaluating the argument passed to builtins.unsafeDiscardOutputDependency");

    NixStringContext context2;
    for (auto && c : context) {
        if (auto * ptr = std::get_if<NixStringContextElem::DrvDeep>(&c.raw)) {
            context2.emplace(NixStringContextElem::Opaque{.path = ptr->drvPath});
        } else {
            /* Can reuse original item */
            context2.emplace(std::move(c).raw);
        }
    }

    v.mkString(*s, context2, state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
unsafeDiscardOutputDependency

```
