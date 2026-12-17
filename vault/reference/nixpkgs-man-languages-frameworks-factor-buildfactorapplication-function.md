---
source: cairns/nixpkgs-man-languages-frameworks-factor-buildfactorapplication-function.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-factor-buildfactorapplication-function

> nixpkgs manual, languages-frameworks/factor.section.md: `buildFactorApplication` function -- `factorPackages.buildFactorApplication` *`buildDesc`* When packaging a Factor application with `buildFactorApplication`, its `override` interface should cont...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/factor.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-factor-buildFactorApplication-func

### `buildFactorApplication` function {#ssec-factor-buildFactorApplication-func}

`factorPackages.buildFactorApplication` *`buildDesc`*

When packaging a Factor application with [`buildFactorApplication`](#ssec-factor-buildFactorApplication-func), its [`override`](#sec-pkg-override) interface should contain the `factorPackages` argument.
For example:
```nix
{
  lib,
  fetchurl,
  factorPackages,
}:

factorPackages.buildFactorApplication (finalAttrs: {
  pname = "foo";
  version = "1.0";

  src = fetchurl {
    url = "https://some-forge.org/foo-${finalAttrs.version}.tar.gz";
  };
})
```

The `buildFactorApplication` function expects the following source structure for a package `foo-1.0` and produces a `/bin/foo` application:
```
foo-1.0/
  foo/
    foo.factor
    deploy.factor
  <more files and directories>...
```

It provides the additional attributes `vocabName` and `binName` to cope with naming deviations.
The `deploy.factor` file controls how the application is deployed and is documented in the Factor online documentation on the `deploy` facility.

Use the `preInstall` or `postInstall` hooks to copy additional files and directories to `out/`.
The function itself only builds the application in `/lib/factor/` and a wrapper in `/bin/`.

A more complex example shows how to specify runtime dependencies and additional Factor vocabularies at the example of the `painter` Factor application:
```nix
{
  lib,
  fetchFromGitHub,
  factorPackages,
  curl,
}:

factorPackages.buildFactorApplication (finalAttrs: {
  pname = "painter";
  version = "1";

  factor-lang = factorPackages.factor-minimal-gui;

  src = fetchFromGitHub {
    name = finalAttrs.vocabName;
    owner = "Capital-EX";
    repo = "painter";
    rev = "365797be8c4f82440bec0ad0a50f5a858a06c1b6";
    hash = "sha256-VdvnvKNGcFAtjWVDoxyYgRSyyyy0BEZ2MZGQ71O8nUI=";
  };

  sourceRoot = ".";

  enableUI = true;
  extraVocabs = [ factorPackages.bresenham ];

  extraPaths = with finalAttrs.factor-lang; binPackages ++ defaultBins ++ [ curl ];

})
```

The use of the `src.name` and `sourceRoot` attributes conveniently establish the necessary `painter` vocabulary directory that is needed for the deployment to work.

It requires the packager to specify the full set of binaries to be made available at runtime.
This enables the standard pattern for application packages to specify all runtime dependencies explicitly without the Factor runtime interfering.

`buildFactorApplication` is a wrapper around `stdenv.mkDerivation` and takes all of its attributes.
Additional attributes that are understood by `buildFactorApplication`:

*`buildDesc`* (Function or attribute set)

: A build description similar to `stdenv.mkDerivation` with the following attributes:

  `vocabName` (String; _optional_)

  : is the path to the vocabulary to be deployed relative to the source root.
    So, directory `foo/` from the example above could be `extra/deep/down/foo`.
    Use this to maintain Factor's vocabulary hierarchy and distribute the same source tree as a stand-alone application and as a library in the Factor development environment via the `extraVocabs` attribute.

  `binName` (String; _optional_)

  : is the name of the resulting binary in `/bin/`.
    It defaults to the last directory component in `vocabName`.
    It is also added as the `meta.mainProgram` attribute to facilitate `nix run`.

  `enableUI` (Boolean; _optional_)

  : is `false` by default.
    Set this to `true` when you ship a graphical application.

  `extraLibs` (List; _optional_)

  : adds additional libraries as runtime dependencies.
    Defaults to `[]` and is concatenated with `runtimeLibs` from the used factor-lang package.
    Use `factor-minimal` to minimize the closure of runtime libraries.

  `extraPaths` (List; _optional_)

  : adds additional binaries to the runtime PATH environment variable (without adding their libraries, as well).
    Defaults to `[]` and is concatenated with `defaultBins` and `binPackages` from the used factor-lang package.
    Use `factor-minimal` to minimize the closure of runtime libraries.

  `deployScriptText` (String; _optional_)

  : is the actual deploy Factor file that is executed to deploy the application.
    You can change it if you need to perform additional computation during deployment.

  `factor-lang` (Package; _optional_)

  : overrides the Factor package to use to deploy this application, which also affects the default library bindings and programs in the runtime PATH.
    It defaults to `factor-lang` when `enableUI` is turned on and `factor-no-gui` when it is turned off.
    Applications that use only Factor libraries without external bindings or programs may set this to `factor-minimal` or `factor-minimal-gui`.

## Related cairns

- [[nix-reference]]
