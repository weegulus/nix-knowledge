---
source: cairns/nixpkgs-man-languages-frameworks-agda-writing-agda-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-agda-writing-agda-packages

> nixpkgs manual, languages-frameworks/agda.section.md: Writing Agda packages -- To write a nix derivation for an Agda library, first check that the library has a (single) `*.agda-lib` file.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/agda.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#writing-agda-packages

## Writing Agda packages {#writing-agda-packages}

To write a nix derivation for an Agda library, first check that the library has a (single) `*.agda-lib` file.

A derivation can then be written using `agdaPackages.mkDerivation`. This has similar arguments to `stdenv.mkDerivation` with the following additions:

* `libraryName` should be the name that appears in the `*.agda-lib` file, defaulting to `pname`.
* `libraryFile` should be the file name of the `*.agda-lib` file, defaulting to `${libraryName}.agda-lib`.

Here is an example `default.nix`

```nix
{
  nixpkgs ? <nixpkgs>,
}:
with (import nixpkgs { });
agdaPackages.mkDerivation {
  version = "1.0";
  pname = "my-agda-lib";
  src = ./.;
  buildInputs = [ agdaPackages.standard-library ];
}
```

## Related cairns

- [[nix-reference]]
