+++
name = "nix-lib-options-showoption"
description = "lib.options.showOption -- Convert an option, described as a list of the option parts to a human-readable version."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-showoption", "lib-showoption"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.showOption

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:818` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.showOption`

noogle: https://noogle.dev/f/lib/options/showOption/

Convert an option, described as a list of the option parts to a
human-readable version.

# Inputs

`parts`

: 1\. Function argument

# Examples
:::{.example}
## `showOption` usage example

```nix
(showOption ["foo" "bar" "baz"]) == "foo.bar.baz"
  (showOption ["foo" "bar.baz" "tux"]) == "foo.\"bar.baz\".tux"
  (showOption ["windowManager" "2bwm" "enable"]) == "windowManager.\"2bwm\".enable"

Placeholders will not be quoted as they are not actual values:
  (showOption ["foo" "*" "bar"]) == "foo.*.bar"
  (showOption ["foo" "<name>" "bar"]) == "foo.<name>.bar"
  (showOption ["foo" "<myPlaceholder>" "bar"]) == "foo.<myPlaceholder>.bar"
```

:::
