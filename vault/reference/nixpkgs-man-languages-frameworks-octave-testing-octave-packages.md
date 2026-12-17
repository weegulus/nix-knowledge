---
source: cairns/nixpkgs-man-languages-frameworks-octave-testing-octave-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-octave-testing-octave-packages

> nixpkgs manual, languages-frameworks/octave.section.md: Testing Octave packages -- Octave packages built using the `buildOctavePackage` function do not have a `checkPhase` or `installCheckPhase`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/octave.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sssec-testing-octave-packages

### Testing Octave packages {#sssec-testing-octave-packages}

Octave packages built using the `buildOctavePackage` function do not have a `checkPhase` or `installCheckPhase`.
Instead, the tests `testOctaveBuildEnv` and `testOctavePkgTests` are added to the package's `passthru.tests`.

`passthru.tests.testOctaveBuildEnv` tests whether the package can be used by `octave.withPackages` successfully.

`passthru.tests.testOctavePkgTests` runs a `pkg test` command for the package.
If the package needs additional inputs to successfully run the tests, the `nativeOctavePkgTestInputs` attribute can be specified.
If the package needs environment variables to be set to successfully run the tests, ensure that `__structuredAttrs = true;` in the package, then set the environment variables you need in `octavePkgTestEnv` (which should be an attrset where the key is the name of the variable and the value is its value (as a string)).

## Related cairns

- [[nix-reference]]
