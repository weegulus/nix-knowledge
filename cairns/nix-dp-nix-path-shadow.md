+++
name = "nix-dp-nix-path-shadow"
description = "deprecated language feature nix-path-shadow -- Shadowing `<nix/fetchurl.nix>` by configuring the *nix path* to a value containing `nix=/some/path` is deprecated."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-nix-path-shadow"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: nix-path-shadow

re-allow with `extra-deprecated-features = nix-path-shadow` in nix.conf (Lix's deprecation mechanism).

## availability

| implementation | known |
|---|---|
| nix 2.35.6+jobserver (live) | no (no deprecated-features mechanism dumped) |
| nix 2.36.0 | no (no deprecated-features mechanism dumped) |
| determinate 3.24.5-main.59ec5e4 | no (no deprecated-features mechanism dumped) |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no (no deprecated-features mechanism dumped) |
| nixdram 2.36.0-4 | no (no deprecated-features mechanism dumped) |
| nixsuper 2.35.0pre-b327961 | no (no deprecated-features mechanism dumped) |

## doc (lix 2.95.4, lix 2.96.0)

Shadowing `<nix/fetchurl.nix>` by configuring the [*nix path*](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-nixPath) to a value containing `nix=/some/path` is deprecated.
The namespace `nix` in the Nix path is reserved for usage in internal code, and overriding it may result in nontrivial breakage.
