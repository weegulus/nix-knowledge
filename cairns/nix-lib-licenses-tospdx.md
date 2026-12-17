+++
name = "nix-lib-licenses-tospdx"
description = "lib.licenses.toSPDX -- Convert a license expression to an SPDX license expression string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-licenses-tospdx"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.licenses.toSPDX

source: https://noogle.dev/f/lib/licenses/toSPDX/ (fetched 2026-12-08T03:37:32Z, noogle's nixpkgs master, not the pin this reference was generated from)

### toSPDX

## lib.licenses.toSPDX

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Convert a license expression to an SPDX license expression string.

### Inputs

`license`

License expression which to convert to an spdx expression

### Type

```
toSPDX :: AttrSet -> String

```

### Example

### `lib.licenses.toSPDX` usage example

```
toSPDX (with lib.licenses; AND [ ncsa (WITH asl20 llvm-exception) ])
=> "NCSA AND (Apache-2.0 WITH LLVM-exception)"

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
toSPDX =
    license:
    let
      mkBracket =
        x:
        if x.licenseType == "compound" || x.licenseType == "exception" then "(${toSPDX x})" else toSPDX x;
    in
    if license.licenseType == "simple" then
      license.spdxId or "LicenseRef-nixos-${license.shortName}"
    else if license.licenseType == "compound" then
      lib.concatMapStringsSep " ${license.operator} " (x: mkBracket x) license.licenses
    else if license.licenseType == "exception" then
      "${mkBracket license.license} ${license.operator} ${mkBracket license.exception}"
    else if license.licenseType == "plus" then
      "${mkBracket license.license}${license.operator}"
    else
      throw "Unknown license type";

```
