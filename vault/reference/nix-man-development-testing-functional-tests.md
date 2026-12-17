---
source: cairns/nix-man-development-testing-functional-tests.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-testing-functional-tests

> nix 2.35.6+jobserver (live) manual, development/testing.md: Functional tests -- The functional tests reside under the `tests/functional` directory and are listed in `tests/functional/meson.build`.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/testing.md`
url: https://nix.dev/manual/nix/latest/development/testing.html

## Functional tests

The functional tests reside under the `tests/functional` directory and are listed in `tests/functional/meson.build`.
Each test is a bash script.

Functional tests are run during `installCheck` in the `nix` package build, as well as separately from the build, in VM tests.

## Related cairns

- [[nix-reference]]
