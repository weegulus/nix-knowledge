---
source: cairns/nixpkgs-man-languages-frameworks-swift-packaging-with-swiftpm2nix.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-packaging-with-swiftpm2nix

> nixpkgs manual, languages-frameworks/swift.section.md: Packaging with `swiftpm2nix` -- The first step is to run the generator:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-packaging-with-swiftpm2nix

### Packaging with `swiftpm2nix` {#ssec-swift-packaging-with-swiftpm2nix}

The first step is to run the generator:

```sh
cd /path/to/my/project
# Enter a Nix shell with the required tools.
nix-shell -p swift swiftpm swiftpm2nix
# First, make sure the workspace is up-to-date.
swift package resolve
# Now generate the Nix code.
swiftpm2nix
```

This produces some files in a directory `nix`, which will be part of your Nix  expression.
The next step is to write that expression:

```nix
{
  stdenv,
  swift,
  swiftpm,
  swiftpm2nix,
  fetchFromGitHub,
}:

let
  # Pass the generated files to the helper.
  generated = swiftpm2nix.helpers ./nix;

in
stdenv.mkDerivation (finalAttrs: {
  pname = "myproject";
  version = "0.0.0";

  src = fetchFromGitHub {
    owner = "nixos";
    repo = "myproject";
    tag = finalAttrs.version;
    hash = "";
  };

  # Including SwiftPM as a nativeBuildInput provides a buildPhase for you.
  # This by default performs a release build using SwiftPM, essentially:
  #   swift build -c release
  nativeBuildInputs = [
    swift
    swiftpm
  ];

  # The helper provides a configure snippet that will prepare all dependencies
  # in the correct place, where SwiftPM expects them.
  configurePhase = ''
    runHook preConfigure

    ${generated.configure}

    runHook postConfigure
  '';

  installPhase = ''
    runHook preInstall

    # This is a special function that invokes swiftpm to find the location
    # of the binaries it produced.
    binPath="$(swiftpmBinPath)"
    # Now perform any installation steps.
    mkdir -p $out/bin
    cp $binPath/myproject $out/bin/

    runHook postInstall
  '';
})
```

#### prefetch-swiftpm-deps {#ssec-swiftpm-prefetch-dependencies}

`prefetch-swiftpm-deps` is a package in Nixpkgs that calculates the hash required by `fetchSwiftPMDeps`.
It is intended for use in update scripts.
If you perform non-trivial manipulations of or apply patches to `Package.resolved` in `fetchSwiftPMDeps`, you must perform the same manipulations in your update script before passing it to `prefetch-swiftpm-deps`.

```console
$ ls
Package.resolved  Package.swift  Sources
$ prefetch-swiftpm-deps Package.resolved
...
sha256-AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=
```

Note: `prefetch-swiftpm-deps` takes an optional third argument for where to save the dependencies.
This is used in the implementation of `fetchSwiftPMDeps` and is not intended for general use.
You can (and should) omit it in your update scripts.

#### Patching dependencies {#ssec-swiftpm-patching-dependencies}

In some cases, it may be necessary to patch a SwiftPM dependency.
SwiftPM dependencies are located in `.build/checkouts`, but the `swiftpm2nix` helper provides these as symlinks to read-only `/nix/store` paths.
To patch them, we need to make them writable.

A special function `swiftpmMakeMutable` is available to replace the symlink with a writable copy:

```nix
{
  configurePhase = ''
    runHook preConfigure

    ${generated.configure}

    # Replace the dependency symlink with a writable copy.
    swiftpmMakeMutable swift-crypto
    # Now apply a patch.
    patch -p1 -d .build/checkouts/swift-crypto -i ${./some-fix.patch}

    runHook postConfigure
  '';
}
```

## Related cairns

- [[nix-reference]]
