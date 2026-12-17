---
source: cairns/nixos-man-configuration-adding-custom-packages-building-with-nix.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-adding-custom-packages-building-with-nix

> NixOS manual, configuration/adding-custom-packages.section.md: Building with Nix -- This can be done either in-tree or out-of-tree.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/adding-custom-packages.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-custom-packages-nix

## Building with Nix {#sec-custom-packages-nix}

This can be done either in-tree or out-of-tree. For an in-tree build, you can
clone the Nixpkgs repository, add the package to your clone, and (optionally)
submit a patch or pull request to have it accepted into the main Nixpkgs
repository. This is described in detail in the [Nixpkgs
manual](https://nixos.org/nixpkgs/manual). In short, you clone Nixpkgs:

```ShellSession
$ git clone https://github.com/NixOS/nixpkgs
$ cd nixpkgs
```

Then you write and test the package as described in the Nixpkgs manual.
Finally, you add it to [](#opt-environment.systemPackages), e.g.

```nix
{ environment.systemPackages = [ pkgs.my-package ]; }
```

and you run `nixos-rebuild`, specifying your own Nixpkgs tree:

```ShellSession
# nixos-rebuild switch -I nixpkgs=/path/to/my/nixpkgs
```

The second possibility is to add the package outside of the Nixpkgs
tree. For instance, here is how you specify a build of the
[GNU Hello](https://www.gnu.org/software/hello/) package directly in
`configuration.nix`:

```nix
{
  environment.systemPackages =
    let
      my-hello = pkgs.stdenv.mkDerivation (finalAttrs: {
        pname = "hello";
        version = "2.8";
        src = pkgs.fetchurl {
          url = "mirror://gnu/hello/hello-${finalAttrs.version}.tar.gz";
          hash = "sha256-5rd/gffPfa761Kn1tl3myunD8TuM+66oy1O7XqVGDXM=";
        };
      });
    in
    [ my-hello ];
}
```

Of course, you can also move the definition of `my-hello` into a
separate Nix expression, e.g.

```nix
{ environment.systemPackages = [ (pkgs.callPackage ./my-hello.nix { }) ]; }
```

where `my-hello.nix` contains:

```nix
{ stdenv, fetchurl }: # declare dependencies as arguments

stdenv.mkDerivation (finalAttrs: {
  pname = "hello";
  version = "2.8";
  src = fetchurl {
    url = "mirror://gnu/hello/hello-${finalAttrs.version}.tar.gz";
    hash = "sha256-5rd/gffPfa761Kn1tl3myunD8TuM+66oy1O7XqVGDXM=";
  };
})
```

This allows testing the package without building a whole system configuration:

```ShellSession
$ nix-build -E 'with import <nixpkgs> { }; callPackage ./my-hello.nix { }'
$ ./result/bin/hello
Hello, world!
```

## Related cairns

- [[nix-reference]]
