+++
name = "nix-pkgs-beampackages-beampackages-buildrebar3-extenddrvargs"
description = "pkgs.beamPackages.beamPackages.buildRebar3.extendDrvArgs -- extendDrvArgs pkgs.beamPackages.beamPackages.buildRebar3.extendDrvArgs Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-beampackages-beampackages-buildrebar3-extenddrvargs", "pkgs-beampackages-buildrebar3-extenddrvargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.beamPackages.beamPackages.buildRebar3.extendDrvArgs

source: https://noogle.dev/f/pkgs/beamPackages/beamPackages/buildRebar3/extendDrvArgs/ (fetched 2026-12-08T03:56:43Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.beamPackages.buildRebar3.extendDrvArgs`

### extendDrvArgs

## pkgs.beamPackages.beamPackages.buildRebar3.extendDrvArgs

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.beamPackages.buildRebar3.extendDrvArgs

### Implementation

The following is the current implementation of this function.

```
finalAttrs:
    {
      beamDeps ? [ ],
      buildPlugins ? [ ],

      enableDebugInfo ? false,
      erlangCompilerOptions ? [ ],
      # Deterministic Erlang builds remove full system paths from debug information
      # among other things to keep builds more reproducible. See their docs for more:
      # https://www.erlang.org/doc/man/compile
      erlangDeterministicBuilds ? true,
      ...
    }@args:
    let
      rebar3Custom = rebar3WithPlugins {
        plugins = buildPlugins;
      };
    in
    {
      pname = args.name;
      name = "erlang${erlang.version}-${args.name}-${finalAttrs.version}";

      nativeBuildInputs = (args.nativeBuildInputs or [ ]) ++ [
        erlang
        rebar3Custom

        rebarDevendorPatchHook
        beamCopySourceHook
        beamModuleInstallHook
        rebar3CompileHook
      ];

      buildInputs = (args.buildInputs or [ ]) ++ [
        openssl
        libyaml
      ];

      propagatedBuildInputs = lib.unique beamDeps;

      __structuredAttrs = true;
      strictDeps = true;

      env = {
        ERL_COMPILER_OPTIONS =
          let
            options = erlangCompilerOptions ++ lib.optionals erlangDeterministicBuilds [ "deterministic" ];
          in
          "[${lib.concatStringsSep "," options}]";

        beamModuleName = args.name;
      }
      // (args.env or { });

      setupHook = writeText "setupHook.sh" ''
        addToSearchPath ERL_LIBS "$1/lib/erlang/lib/"
      '';

      meta = {
        inherit (erlang.meta) platforms;
      }
      // (args.meta or { });

      passthru = {
        inherit beamDeps;
      };
    }
    // lib.optionalAttrs (args.name == "certifi") {
      postPatch = (args.postPatch or "") + ''
        cp ${cacert}/etc/ssl/certs/ca-bundle.crt priv/cacerts.pem
      '';
    }

```
