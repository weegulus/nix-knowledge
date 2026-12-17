+++
name = "nix-lib-generators-togitini"
description = "lib.generators.toGitINI -- Generate a git-config file from an attrset."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-togitini"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.toGitINI

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/generators.nix:392` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/generators/toGitINI/

Generate a git-config file from an attrset.

It has two major differences from the regular INI format:

1. values are indented with tabs
2. sections can have sub-sections

Further: [git-config examples](https://git-scm.com/docs/git-config#EXAMPLES)

# Examples
:::{.example}
## `lib.generators.toGitINI` usage example

```nix
generators.toGitINI {
  url."ssh://git@github.com/".insteadOf = "https://github.com";
  user.name = "edolstra";
}

> [url "ssh://git@github.com/"]
>   insteadOf = "https://github.com"
>
> [user]
>   name = "edolstra"
```

:::

# Inputs

`attrs`

: Key-value pairs to be converted to a git-config file.
  See the [git-config documentation](https://git-scm.com/docs/git-config#_variables) for possible values.
