+++
name = "nixpkgs-man-styleguide-one-sentence-per-line"
description = "nixpkgs manual, styleguide.md: One sentence per line -- Put each sentence in its own line."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/styleguide.md`

### One sentence per line

Put each sentence in its own line.

**Don't:**

```
Write short sentences. One per unit of thought.
```

**Do:**

```
Write short sentences.
One per unit of thought.
```

This is [semantic line break](https://sembr.org/).
It makes reviews and suggestions much easier, since GitHub's review system is based on lines.

A single line break on source markdown renders output in the same line.
Two consecutive line breaks will render a line break in the output.
