---
source: cairns/nixpkgs-man-styleguide-grammar-and-style.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-styleguide-grammar-and-style

> nixpkgs manual, styleguide.md: Grammar and style -- Sentence structure: - Use simple, direct sentences - Break complex ideas into multiple short sentences - Avoid nested clauses Bad: The following command, whi...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/styleguide.md`

### Grammar and style

**Sentence structure:**

- Use simple, direct sentences
- Break complex ideas into multiple short sentences
- Avoid nested clauses

**Bad:**

> The following command, which utilizes nixos-generate-config to produce a comprehensive hardware configuration, will write the results back into the respective configuration directory located on your local machine.

What the user does is hidden in the middle.
`nixos-generate-config` is a leaked implementation detail.
Users care about *detecting hardware*, not *the tool that does it*.

**Good:**

> This command detects your hardware and saves the configuration.

## Related cairns

- [[nix-reference]]
