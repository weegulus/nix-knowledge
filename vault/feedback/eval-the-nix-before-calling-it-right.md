---
source: cairns/eval-the-nix-before-calling-it-right.md
tags: [nix, eval, verification, dynamic-attribute, hjem]
type: feedback
status: migrated
verified: 2026-11-22
---

# eval-the-nix-before-calling-it-right

> A nix edit is not right until the host toplevel EVALUATES. A formatter, a tool's own config validator and a string eval of the snippet all pass while a module has two `hjem.users.${username}` definitions, which nix rejects with 'dynamic attribute already defined'.

Measured 2026-11-22: the toplevel eval below reproduced the error on a module with a duplicated interpolated attribute path, and evaluated cleanly once the entries were merged under one path.

## The failure

A second top-level line such as `hjem.users.${username}.xdg.config.files."<new>.toml".text = ...` added below an existing `hjem.users.${username}.xdg.config.files."<other>.toml" = {...}` passes nixfmt, passes the target program's own `config validate` on a scratch copy, and passes `nix-instantiate --eval` of the string literal. The real rebuild then fails with an error of the form:

`error: dynamic attribute '<name>' already defined at <file>:<line>`

The duplicate is readable in the diff of the edit itself.

## Why the checks miss it

Nix merges two plain attribute paths in one set (`a.b.c = 1; a.b.d = 2;`) but NOT two paths that start with the same interpolated name (`${x}`), because the name is only known at eval time; it throws instead. Formatting, the template's own validator and a string eval never evaluate the module, so none of them can see it.

## The rule

Before calling any config edit right, evaluate the host toplevel, for example `nix eval --impure --raw --read-only --expr` on the host's `config.system.build.toplevel.drvPath`. It prints a drv path or the error, and builds nothing. Then read the diff of the edit.

Where one `${username}` path already exists in a file, put the new entry inside it (`hjem.users.${username}.xdg.config.files = { ... };` is the shape) rather than adding a second top-level line with the same interpolated prefix.

## Related cairns

- [[hjem-clobber-persist]]
