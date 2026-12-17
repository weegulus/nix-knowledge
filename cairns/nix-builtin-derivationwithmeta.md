+++
name = "nix-builtin-derivationwithmeta"
description = "builtins.derivationWithMeta -- Create a derivation with metadata."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-derivationwithmeta"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.derivationWithMeta

`builtins.derivationWithMeta` -- constant

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | experimental, needs `provenance` (function) |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (determinate 3.24.5-main.59ec5e4)

Create a derivation with metadata.
`derivationWithMeta` takes the same attributes as [`derivation`](@docroot@/language/derivations.md) plus an optional `__meta` attribute set.

Nix records `__meta` as JSON in the [provenance](@docroot@/development/experimental-features.md#xp-feature-provenance) of the derivation and of any outputs that Nix builds from it, while [`nix provenance show`](@docroot@/command-ref/new-cli/nix3-provenance-show.md) displays it.
`__meta` doesn't affect the derivation's store path and Nix doesn't pass it to the builder.
Nix doesn't update the provenance of outputs that already exist, such as outputs that were built earlier or substituted.

```nix
builtins.derivationWithMeta {
  name = "hello";
  system = builtins.currentSystem;
  builder = "/bin/sh";
  args = [ "-c" "echo hello > $out" ];
  __meta = {
    description = "Prints a greeting";
    license = "MIT";
  };
}
```

See [Derivation metadata](@docroot@/language/derivation-metadata.md) for details.
