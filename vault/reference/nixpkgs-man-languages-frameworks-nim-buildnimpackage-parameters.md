---
source: cairns/nixpkgs-man-languages-frameworks-nim-buildnimpackage-parameters.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-nim-buildnimpackage-parameters

> nixpkgs manual, languages-frameworks/nim.section.md: `buildNimPackage` parameters -- The `buildNimPackage` function takes an attrset of parameters that are passed on to `stdenv.mkDerivation`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/nim.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#buildnimpackage-parameters

### `buildNimPackage` parameters {#buildnimpackage-parameters}

The `buildNimPackage` function takes an attrset of parameters that are passed on to `stdenv.mkDerivation`.

The following parameters are specific to `buildNimPackage`:

* `lockFile`: JSON formatted lockfile.
* `nimbleFile`: Specify the Nimble file location of the package being built
  rather than discover the file at build-time.
* `nimRelease ? true`: Build the package in *release* mode.
* `nimDefines ? []`: A list of Nim defines. Key-value tuples are not supported.
* `nimFlags ? []`: A list of command line arguments to pass to the Nim compiler.
  Use this to specify defines with arguments in the form of `-d:${name}=${value}`.
* `nimDoc` ? false`: Build and install HTML documentation.

## Related cairns

- [[nix-reference]]
