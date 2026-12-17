+++
name = "nix-attrset-yaml-alphabetical"
description = "Nix attrsets have no order: they serialize alphabetically, and pkgs.formats.yaml sorts keys A-Z with no toggle, so the key order of a map generated from a nix attrset cannot be controlled. When a consumer honors key order, inject the ordered map as raw text in a post-generation step."
type = "reference"
tags = ["nix", "yaml", "attrset", "pkgs.formats", "ordering", "serialization"]
related = []
status = "migrated"
verified = 2026-08-01
+++

**Nix attrsets are unordered.** When nix serializes one (to JSON via `builtins.toJSON`, structured attrs, or `pkgs.formats.*`), the keys come out **alphabetically sorted**, always. `pkgs.formats.yaml { }` is `remarshal`'s `json2yaml` reading nix's `$NIX_ATTRS_JSON_FILE` (already A-Z), so there is **no sort toggle** -- the sort happens at nix's attrset-to-JSON step, upstream of the yaml converter.

Measured 2026-08-01: feeding `(pkgs.formats.yaml {}).generate` an attrset `{zeta=1; alpha=2; mid=3;}` produced output ordered `alpha/mid/zeta`. Read in nixpkgs `pkgs/pkgs-lib/formats.nix`: the yaml generator is `remarshal json2yaml` over `$NIX_ATTRS_JSON_FILE`, and nix pre-sorts attrset keys in that structured-attrs JSON -- no sort flag exists.

**Why it bites:** any config format where **key order is semantically meaningful** and you generate it from a nix attrset will render alphabetized, not in your intended order. Typical case: a service that builds a tab row or menu from the order of a dict's keys. A nix `{ zeta = {}; alpha = {}; mid = {}; }` renders `alpha, mid, zeta` A-Z, so the displayed order is not the one you wrote. The consumer reads yaml order correctly if it is given ordered yaml text -- the loss is purely at the nix serialization.

**There is no ordered-map type in nix.** Nix lists are ordered, but a YAML *mapping* needs ordered keys, and no nix value gives you that through the format helpers.

## The fix pattern

Do not put the order-sensitive map in the nix attrset at all. Instead:

1. drop that key from the generated config,
2. author the ordered map as a raw text fragment (`pkgs.writeText` with a `''...''` yaml heredoc -- nix strips the common indentation deterministically, so indentation stays correct),
3. append or splice it into the generated file via a post-generation step (for example a systemd `ExecStartPost` step that appends the ordered file to the generated config).

This keeps the rest of the nix `settings` block as an attrset and only special-cases the ordered map.

**Heavier alternative**, if a post-gen append is not available: hand-author the whole config file and point the service at it. This loses the attrset convenience and often complicates secret handling, so the append/splice is almost always cleaner.
