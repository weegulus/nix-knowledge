---
source: cairns/nixpkgs-man-getting-started-first-package-package-pet-with-buildgomodule.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-getting-started-first-package-package-pet-with-buildgomodule

> nixpkgs manual, getting-started/first-package.chapter.md: Package `pet` with `buildGoModule` --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/getting-started/first-package.chapter.md`

# Package `pet` with `buildGoModule`

```nix
# package.nix
{
  buildGoModule,
  fetchFromGitHub,
  lib,
}:
buildGoModule (finalAttrs: {
  pname = "pet";
  version = "0.3.4";

  src = fetchFromGitHub {
    owner = "knqyf263";
    repo = "pet";
    tag = "v${finalAttrs.version}";
    hash = "sha256-Gjw1dRrgM8D3G7v6WIM2+50r4HmTXvx0Xxme2fH9TlQ=";
  };

  vendorHash = "sha256-6hCgv2/8UIRHw1kCe3nLkxF23zE/7t5RDwEjSzX3pBQ=";

  meta = {
    description = "Simple command-line snippet manager, written in Go";
    homepage = "https://github.com/knqyf263/pet";
    license = lib.licenses.mit;
    maintainers = with lib.maintainers; [ kalbasit ];
  };
})
```

:::

`buildGoModule` needs `pname`, `version`, `src`, and `vendorHash`.

Pin Nixpkgs and call the package from `default.nix`:

```nix
# default.nix
let
  nixpkgs = fetchTarball "https://channels.nixos.org/nixos-unstable/nixexprs.tar.zst";
  pkgs = import nixpkgs { };
in
pkgs.callPackage ./package.nix { }
```

Build it:

```shell
$ nix-build ./default.nix
# or equivalent
$ nix-build
```

Run it:

```shell
$ ./result/bin/pet --help
pet - Simple command-line snippet manager.
```

`vendorHash` pins the fetched dependencies.
To find its value:

1. Set `vendorHash` to an empty string `""`.
2. Run `nix-build`.
3. Copy the correct value from the error into `vendorHash`.

See the [Go reference](#sec-language-go) for every attribute and advanced usage.

## Related cairns

- [[nix-reference]]
