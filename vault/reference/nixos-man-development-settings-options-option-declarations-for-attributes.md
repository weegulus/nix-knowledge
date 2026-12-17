---
source: cairns/nixos-man-development-settings-options-option-declarations-for-attributes.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-settings-options-option-declarations-for-attributes

> NixOS manual, development/settings-options.section.md: Option declarations for attributes -- Some `settings` attributes may deserve some extra care.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/settings-options.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-settings-attrs-options

### Option declarations for attributes {#sec-settings-attrs-options}

Some `settings` attributes may deserve some extra care. They may need a
different type, default or merging behavior, or they are essential
options that should show their documentation in the manual. This can be
done using [](#sec-freeform-modules).

We extend above example using freeform modules to declare an option for
the port, which will enforce it to be a valid integer and make it show
up in the manual.

::: {#ex-settings-typed-attrs .example}

## Related cairns

- [[nix-reference]]
