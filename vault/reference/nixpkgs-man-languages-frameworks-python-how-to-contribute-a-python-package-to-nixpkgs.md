---
source: cairns/nixpkgs-man-languages-frameworks-python-how-to-contribute-a-python-package-to-nixpkgs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-python-how-to-contribute-a-python-package-to-nixpkgs

> nixpkgs manual, languages-frameworks/python.section.md: How to contribute a Python package to nixpkgs? -- Packages inside nixpkgs must use the `buildPythonPackage` or `buildPythonApplication` function directly, because we can only provide security support for non...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/python.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tools

### How to contribute a Python package to nixpkgs? {#tools}

Packages inside nixpkgs must use the [`buildPythonPackage`](#buildpythonpackage-function) or [`buildPythonApplication`](#buildpythonapplication-function) function directly,
because we can only provide security support for non-vendored dependencies.

We recommend [nix-init](https://github.com/nix-community/nix-init) for creating new python packages within nixpkgs,
as it already prefetches the source, parses dependencies for common formats and prefills most things in `meta`.
When using the tool, pull from the original source repository instead of PyPI, if possible.

See also [contributing section](#contributing).

## Related cairns

- [[nix-reference]]
