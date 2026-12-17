+++
name = "nixpkgs-man-getting-started-first-package-package-a-go-application"
description = "nixpkgs manual, getting-started/first-package.chapter.md: Package a Go application -- `buildGoModule` builds Go programs that use Go modules."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/getting-started/first-package.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#first-package-go

## Package a Go application {#first-package-go}

`buildGoModule` builds Go programs that use Go modules.

Write the package to `package.nix`:

:::{.example #ex-first-package-go}
