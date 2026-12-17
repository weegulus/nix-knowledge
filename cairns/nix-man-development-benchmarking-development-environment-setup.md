+++
name = "nix-man-development-benchmarking-development-environment-setup"
description = "nix 2.35.6+jobserver (live) manual, development/benchmarking.md: Development Environment Setup -- First, enter the development shell which includes the necessary dependencies:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/benchmarking.md`
url: https://nix.dev/manual/nix/latest/development/benchmarking.html

### Development Environment Setup

First, enter the development shell which includes the necessary dependencies:

```bash
nix develop .#native-ccacheStdenv
```
