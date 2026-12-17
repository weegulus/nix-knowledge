+++
name = "nix-lib-meta-getlicensefromspdxid"
description = "lib.meta.getLicenseFromSpdxId -- Get the corresponding attribute in lib.licenses from the SPDX ID or warn and fallback to `{ shortName = <license string>; }`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-getlicensefromspdxid", "lib-getlicensefromspdxid"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.getLicenseFromSpdxId

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:432` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getLicenseFromSpdxId`

noogle: https://noogle.dev/f/lib/meta/getLicenseFromSpdxId/

Get the corresponding attribute in lib.licenses from the SPDX ID
or warn and fallback to `{ shortName = <license string>; }`.

For SPDX IDs, see https://spdx.org/licenses.
Note that some SPDX licenses might be missing.

# Type

```
getLicenseFromSpdxId :: String -> {
  deprecated :: Bool;
  free :: Bool;
  fullName :: String;
  redistributable :: Bool;
  shortName :: String;
  spdxId :: String;
  url :: String;
}
```

# Examples
:::{.example}
## `lib.meta.getLicenseFromSpdxId` usage example

```nix
lib.getLicenseFromSpdxId "MIT" == lib.licenses.mit
=> true
lib.getLicenseFromSpdxId "mIt" == lib.licenses.mit
=> true
lib.getLicenseFromSpdxId "MY LICENSE"
=> trace: warning: getLicenseFromSpdxId: No license matches the given SPDX ID: MY LICENSE
=> { shortName = "MY LICENSE"; }
```

:::
