+++
name = "nix-lib-meta-getlicensefromspdxidor"
description = "lib.meta.getLicenseFromSpdxIdOr -- Get the corresponding attribute in lib.licenses from the SPDX ID or fallback to the given default value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-getlicensefromspdxidor", "lib-getlicensefromspdxidor"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.getLicenseFromSpdxIdOr

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:488` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getLicenseFromSpdxIdOr`

noogle: https://noogle.dev/f/lib/meta/getLicenseFromSpdxIdOr/

Get the corresponding attribute in lib.licenses from the SPDX ID
or fallback to the given default value.

For SPDX IDs, see https://spdx.org/licenses.
Note that some SPDX licenses might be missing.

# Inputs

`licstr`
: 1\. SPDX ID string to find a matching license

`default`
: 2\. Fallback value when a match is not found

# Type

```
getLicenseFromSpdxIdOr :: String -> a -> ({
  deprecated :: Bool;
  free :: Bool;
  fullName :: String;
  redistributable :: Bool;
  shortName :: String;
  spdxId :: String;
  url :: String;
} | a)
```

# Examples
:::{.example}
## `lib.meta.getLicenseFromSpdxIdOr` usage example

```nix
lib.getLicenseFromSpdxIdOr "MIT" null == lib.licenses.mit
=> true
lib.getLicenseFromSpdxId "mIt" null == lib.licenses.mit
=> true
lib.getLicenseFromSpdxIdOr "MY LICENSE" lib.licenses.free == lib.licenses.free
=> true
lib.getLicenseFromSpdxIdOr "MY LICENSE" null
=> null
lib.getLicenseFromSpdxIdOr "MY LICENSE" (throw "No SPDX ID matches MY LICENSE")
=> error: No SPDX ID matches MY LICENSE
```
:::
