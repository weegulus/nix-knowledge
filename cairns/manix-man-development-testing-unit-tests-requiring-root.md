+++
name = "manix-man-development-testing-unit-tests-requiring-root"
description = "manix 2.37.0pre-5cc4538 manual, development/testing.md: Unit tests requiring root -- In `nix-util-tests`, suites beginning with `Root` require root and are excluded by default."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/development/testing.md`

### Unit tests requiring root

In `nix-util-tests`, suites beginning with `Root` require root and are excluded by default.
To run them on macOS:

```bash
nix build .#nix-util-tests
sudo ./result/bin/nix-util-tests --gtest_filter='Root*'
```
