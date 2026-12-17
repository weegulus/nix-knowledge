+++
name = "nixpkgs-man-styleguide-be-confident"
description = "nixpkgs manual, styleguide.md: Be confident -- State facts."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/styleguide.md`

### Be confident

State facts. Don't hedge with "should," "might," "typically," or "usually" unless the behavior genuinely varies.

**Don't:**

> This should create the configuration file.
>
> The service will usually start automatically.

**Do:**

> This creates the configuration file.
>
> The service starts automatically.
