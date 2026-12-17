+++
name = "nix-lib-meta-licensesspdx"
description = "lib.meta.licensesSpdx -- Mapping of SPDX ID to the attributes in lib.licenses."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-licensesspdx"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.licensesSpdx

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:390` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

Mapping of SPDX ID to the attributes in lib.licenses.

For SPDX IDs, see https://spdx.org/licenses.
Note that some SPDX licenses might be missing.

# Examples
:::{.example}
## `lib.meta.licensesSpdx` usage example

```nix
lib.licensesSpdx.MIT == lib.licenses.mit
=> true
lib.licensesSpdx."MY LICENSE"
=> error: attribute 'MY LICENSE' missing
```

:::
