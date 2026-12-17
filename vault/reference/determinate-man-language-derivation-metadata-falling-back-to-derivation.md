---
source: cairns/determinate-man-language-derivation-metadata-falling-back-to-derivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-language-derivation-metadata-falling-back-to-derivation

> determinate 3.24.5-main.59ec5e4 manual, language/derivation-metadata.md: Falling back to `derivation` -- If the `provenance` feature is disabled, `builtins.derivationWithMeta` doesn't exist.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/language/derivation-metadata.md`

## Falling back to `derivation`

If the `provenance` feature is disabled, `builtins.derivationWithMeta` doesn't exist.
Passing `__meta` to plain `derivation` doesn't work either, because Nix tries to turn it into an environment variable for the builder.
To support both cases, check for the builtin and drop `__meta` when it's missing:

```nix
let
  mkDerivation =
    if builtins ? derivationWithMeta then
      builtins.derivationWithMeta
    else
      attrs: derivation (removeAttrs attrs [ "__meta" ]);
in
mkDerivation {
  # ...
  __meta = {
    description = "Prints a greeting";
  };
}
```

## Related cairns

- [[nix-reference]]
