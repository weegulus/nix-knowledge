---
source: cairns/nixpkgs-man-styleguide-ui-language.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-styleguide-ui-language

> nixpkgs manual, styleguide.md: UI language -- Match UI element names exactly: wording, casing, and spacing (even if a label seems oddly worded).

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/styleguide.md`

### UI language

Match UI element names exactly: wording, casing, and spacing (even if a label seems oddly worded).

**Don't:**

> Click the generator button.
>
> Select the save option.

**Do:**

> Click **Generate a Key**.
>
> Click **Save Changes**.

Someone will go looking for a button labeled "generator." They will not find it. They will be frustrated.

Consistency between documentation and interface builds confidence. Words are part of the interface.

:::{.tip}
This can be tricky as UI changes; we don't yet have a policy in place for how to handle this. We welcome comments and suggestions.
:::

## Related cairns

- [[nix-reference]]
