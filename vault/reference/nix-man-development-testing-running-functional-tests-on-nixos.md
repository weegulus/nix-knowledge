---
source: cairns/nix-man-development-testing-running-functional-tests-on-nixos.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-testing-running-functional-tests-on-nixos

> nix 2.35.6+jobserver (live) manual, development/testing.md: Running functional tests on NixOS -- We run the functional tests not just in the build, but also in VM tests.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/testing.md`
url: https://nix.dev/manual/nix/latest/development/testing.html

### Running functional tests on NixOS

We run the functional tests not just in the build, but also in VM tests.
This helps us ensure that Nix works correctly on NixOS, and environments that have similar characteristics that are hard to reproduce in a build environment.

These can be run with:

```shell
nix build .#hydraJobs.tests.functional_user
```

Generally, this build is sufficient, but in nightly or CI we also test the attributes `functional_root` and `functional_trusted`, in which the test suite is run with different levels of authorization.

## Related cairns

- [[nix-reference]]
