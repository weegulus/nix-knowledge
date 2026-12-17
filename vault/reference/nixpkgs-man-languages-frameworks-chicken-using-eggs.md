---
source: cairns/nixpkgs-man-languages-frameworks-chicken-using-eggs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-chicken-using-eggs

> nixpkgs manual, languages-frameworks/chicken.section.md: Using Eggs -- Eggs described in Nixpkgs are available inside the `chickenPackages.chickenEggs` attrset.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/chicken.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-chicken-using

## Using Eggs {#sec-chicken-using}

Eggs described in Nixpkgs are available inside the
`chickenPackages.chickenEggs` attrset. Including an egg as a build input is
done in the typical Nix fashion. For example, to include support for [SRFI
189](https://srfi.schemers.org/srfi-189/srfi-189.html) in a derivation, one
might write:

```nix
{
  stdenv,
  chicken,
  chickenPackages,
}:

stdenv.mkDerivation {
  pname = "hello";
  version = "1.0";

  src = ./.;

  nativeBuildInputs = [ chicken ];
  buildInputs = [
    chicken
    chickenPackages.chickenEggs.srfi-189
  ];

  buildPhase = ''
    runHook preBuild
    csc hello.scm -o hello
    runHook postBuild
  '';

  installPhase = ''
    runHook preInstall
    install -Dm755 hello -t $out/bin
    runHook postInstall
  '';
}
```

`chicken` has a setup hook which configures the environment variables
`CHICKEN_INCLUDE_PATH` and `CHICKEN_REPOSITORY_PATH` from the eggs among the
inputs. Put `chicken` in `nativeBuildInputs` for `csc`, and in `buildInputs`
for its runtime.

Compile with `csc -static` to link the eggs into the program. Otherwise, the
program loads them at run time and needs `CHICKEN_REPOSITORY_PATH` to find them.

`chicken` puts its runtime in the `lib` output, and eggs put what is only used
to build against them in `dev`.

## Related cairns

- [[nix-reference]]
