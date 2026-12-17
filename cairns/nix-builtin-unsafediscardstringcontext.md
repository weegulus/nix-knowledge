+++
name = "nix-builtin-unsafediscardstringcontext"
description = "builtins.unsafeDiscardStringContext -- Discard the string context from a value that can be coerced to a string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-unsafediscardstringcontext", "lib-strings-unsafediscardstringcontext", "lib-unsafediscardstringcontext"]
related = ["nix-reference", "nix-lib-strings-unsafediscardstringcontext"]
status = "active"
verified = "2026-12-08"
+++

# builtins.unsafeDiscardStringContext

`builtins.unsafeDiscardStringContext s` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Discard the [string context](https://nix.dev/manual/nix/latest/language/string-context.html) from a value that can be coerced to a string.

## doc (lix 2.95.4, lix 2.96.0)

Returns a copy of the string `s` with all string context associated with `s` removed.
Since string context is used for dependency tracking the returned string will also have
*no dependencies* on store objects, even when the original string `s` had such dependencies.

This function is mainly useful when discarding dependencies is explicitly required, e.g.
to produce a string listing all inputs of a derivation without propagating these inputs
as dependencies into all *users* of the listing. For example, the derivation `dep` in the
following example will pull `hello` into its closure despite never using it while `nodep`
will not:

```nix
dep = runCommand "dep" {
  inherit hello;
} "echo hello is at $hello >$out";

nodep = runCommand "nodep" {
  hello = builtins.unsafeDiscardStringContext hello;
} "echo hello is at $hello >$out";
```

This behavior also makes this function unsafe: if `s` contains the path of a
store object that is not present in the store then any use of `s` in a
derivation tree will attempt to realize that path in the store, but no use
of `unsafeDiscardStringContext s` will. This can lead to derivation outputs that
refer to paths that were never created.

Lix cannot determine whether such reference are safe or not and must pass
this obligation to the user.

## noogle

https://noogle.dev/f/builtins/unsafeDiscardStringContext/

aliases: `lib.strings.unsafeDiscardStringContext`, `lib.unsafeDiscardStringContext`
