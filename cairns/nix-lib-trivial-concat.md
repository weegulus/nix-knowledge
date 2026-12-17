+++
name = "nix-lib-trivial-concat"
description = "lib.trivial.concat -- Concatenate two lists Inputs `x` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-concat", "lib-concat", "lib-mergeattrby-buildinputs", "lib-mergeattrby-configureflags", "lib-mergeattrby-nativebuildinputs", "lib-mergeattrby-patches", "lib-mergeattrby-postall", "lib-mergeattrby-prephases", "lib-mergeattrby-propagatedbuildinputs", "lib-misc-mergeattrby-buildinputs", "lib-misc-mergeattrby-configureflags", "lib-misc-mergeattrby-nativebuildinputs", "lib-misc-mergeattrby-patches", "lib-misc-mergeattrby-postall", "lib-misc-mergeattrby-prephases", "lib-misc-mergeattrby-propagatedbuildinputs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.concat

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:191` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concat`, `lib.mergeAttrBy.buildInputs`, `lib.mergeAttrBy.configureFlags`, `lib.mergeAttrBy.nativeBuildInputs`, `lib.mergeAttrBy.patches`, `lib.mergeAttrBy.postAll`, `lib.mergeAttrBy.prePhases`, `lib.mergeAttrBy.propagatedBuildInputs`, `lib.misc.mergeAttrBy.buildInputs`, `lib.misc.mergeAttrBy.configureFlags`, `lib.misc.mergeAttrBy.nativeBuildInputs`, `lib.misc.mergeAttrBy.patches`, `lib.misc.mergeAttrBy.postAll`, `lib.misc.mergeAttrBy.prePhases`, `lib.misc.mergeAttrBy.propagatedBuildInputs`

noogle: https://noogle.dev/f/lib/trivial/concat/

Concatenate two lists

# Inputs

`x`

: 1\. Function argument

`y`

: 2\. Function argument

# Type

```
concat :: [a] -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.trivial.concat` usage example

```nix
concat [ 1 2 ] [ 3 4 ]
=> [ 1 2 3 4 ]
```

:::
