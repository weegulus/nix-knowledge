+++
name = "nix-builtin-filterattrs"
description = "builtins.filterAttrs -- Return an attribute set consisting of the attributes in *attrset* for which the function *f* returns `true`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-filterattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.filterAttrs

`builtins.filterAttrs f attrset` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (determinate 3.24.5-main.59ec5e4)

Return an attribute set consisting of the attributes in *attrset* for which
the function *f* returns `true`. The function *f* is called with two arguments:
the name of the attribute and the value of the attribute. For example,

```nix
builtins.filterAttrs (name: value: name == "foo") { foo = 1; bar = 2; }
```

evaluates to `{ foo = 1; }`.
