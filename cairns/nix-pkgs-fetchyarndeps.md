+++
name = "nix-pkgs-fetchyarndeps"
description = "pkgs.fetchYarnDeps -- fetchYarnDeps pkgs.fetchYarnDeps Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchyarndeps"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchYarnDeps

source: https://noogle.dev/f/pkgs/fetchYarnDeps/ (fetched 2026-12-08T04:03:09Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchYarnDeps

## pkgs.fetchYarnDeps

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
          name ? "offline",
          src ? null,
          hash ? "",
          sha256 ? "",
          mirrorUrl ? null,
          ...
        }@args:
        let
          hash_ =
            if hash != "" then
              {
                outputHashAlgo = null;
                outputHash = hash;
              }
            else if sha256 != "" then
              {
                outputHashAlgo = "sha256";
                outputHash = sha256;
              }
            else
              {
                outputHashAlgo = "sha256";
                outputHash = lib.fakeSha256;
              };
        in
        stdenv.mkDerivation (
          {
            inherit name;

            dontUnpack = src == null;
            dontInstall = true;

            nativeBuildInputs = [
              prefetch-yarn-deps
              cacert
            ];

            impureEnvVars = lib.fetchers.proxyImpureEnvVars;

            env = {
              GIT_SSL_CAINFO = "${cacert}/etc/ssl/certs/ca-bundle.crt";
              NODE_EXTRA_CA_CERTS = "${cacert}/etc/ssl/certs/ca-bundle.crt";
            };

            buildPhase = ''
              runHook preBuild

              yarnLock=''${yarnLock:=$PWD/yarn.lock}
              mkdir -p $out
              (cd $out; prefetch-yarn-deps --verbose --builder $yarnLock ${
                lib.optionalString (mirrorUrl != null) "--mirrorUrl ${lib.escapeShellArg mirrorUrl}"
              })

              runHook postBuild
            '';

            outputHashMode = "recursive";
          }
          // hash_
          // (removeAttrs args (
            [
              "name"
              "hash"
              "sha256"
              "mirrorUrl"
            ]
            ++ (lib.optional (src == null) "src")
          ))
        )

```
