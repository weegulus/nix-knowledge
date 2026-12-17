+++
name = "nixpkgs-man-styleguide-filler-words-and-weak-phrases"
description = "nixpkgs manual, styleguide.md: Filler words and weak phrases -- Cut words and phrases that add length without meaning."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/styleguide.md`

### Filler words and weak phrases

Cut words and phrases that add length without meaning.

Delete on sight:

- "simply", "just", "easily", "basically", "obviously"
- "in order to" → use "to"
- "allows you to" → use the verb directly
- "it's worth noting that" → just say the thing
- no exclamation marks in technical prose

**Don't:**

> Simply run `nixos-rebuild switch`.
>
> In order to deploy, you first need to run the command, which allows you to push the config.
>
> It's worth noting that this requires root access.

**Do:**

> Run `nixos-rebuild switch`.
>
> To deploy, run:
>
> This requires root access.

Every word must earn its place.
