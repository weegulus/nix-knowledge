+++
name = "nix-xp-impure-derivations"
description = "experimental feature impure-derivations -- Allow derivations to produce non-fixed outputs by setting the `__impure` derivation attribute to `true`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-impure-derivations"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: impure-derivations

enable with `experimental-features = impure-derivations` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Allow derivations to produce non-fixed outputs by setting the
`__impure` derivation attribute to `true`. An impure derivation can
have differing outputs each time it is built.

Example:

```
derivation {
  name = "impure";
  builder = /bin/sh;
  __impure = true; # mark this derivation as impure
  args = [ "-c" "read -n 10 random < /dev/random; echo $random > $out" ];
  system = builtins.currentSystem;
}
```

Each time this derivation is built, it can produce a different
output (as the builder outputs random bytes to `$out`).  Impure
derivations also have access to the network, and only fixed-output
or other impure derivations can rely on impure derivations. Finally,
an impure derivation cannot also be
[content-addressed](#xp-feature-ca-derivations).

This is a more explicit alternative to using [`builtins.currentTime`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-currentTime).


Refer to [impure-derivations tracking issue](https://github.com/NixOS/nix/milestone/42) for feature tracking.
