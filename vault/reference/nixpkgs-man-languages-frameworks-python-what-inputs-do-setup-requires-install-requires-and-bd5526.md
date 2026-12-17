---
source: cairns/nixpkgs-man-languages-frameworks-python-what-inputs-do-setup-requires-install-requires-and-bd5526.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-python-what-inputs-do-setup-requires-install-requires-and-bd5526

> nixpkgs manual, languages-frameworks/python.section.md: What inputs do `setup_requires`, `install_requires` and `tests_require` map to? -- In a `setup.py` or `setup.cfg` it is common to declare dependencies: * `setup_requires` corresponds to `build-system` * `install_requires` corresponds to `de...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/python.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#what-inputs-do-setup_requires-install_requires-and-tests_require-map-to

### What inputs do `setup_requires`, `install_requires` and `tests_require` map to? {#what-inputs-do-setup_requires-install_requires-and-tests_require-map-to}

In a `setup.py` or `setup.cfg` it is common to declare dependencies:

* `setup_requires` corresponds to `build-system`
* `install_requires` corresponds to `dependencies`
* `tests_require` corresponds to [`nativeCheckInputs`](#var-stdenv-nativeCheckInputs)

## Related cairns

- [[nix-reference]]
