+++
name = "nix-pkgs-beampackages-beampackages-buildmix-extenddrvargs"
description = "pkgs.beamPackages.beamPackages.buildMix.extendDrvArgs -- extendDrvArgs pkgs.beamPackages.beamPackages.buildMix.extendDrvArgs Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-beampackages-beampackages-buildmix-extenddrvargs", "pkgs-beampackages-buildmix-extenddrvargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.beamPackages.beamPackages.buildMix.extendDrvArgs

source: https://noogle.dev/f/pkgs/beamPackages/beamPackages/buildMix/extendDrvArgs/ (fetched 2026-12-08T03:56:35Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.beamPackages.buildMix.extendDrvArgs`

### extendDrvArgs

## pkgs.beamPackages.beamPackages.buildMix.extendDrvArgs

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.beamPackages.buildMix.extendDrvArgs

### Implementation

The following is the current implementation of this function.

```
finalAttrs:
    {
      beamDeps ? [ ],
      mixEnv ? "prod",
      mixTarget ? "host",

      # Allow passing compile time config instead of an empty config
      appConfigPath ? null,

      enableDebugInfo ? false,
      erlangCompilerOptions ? [ ],
      # Deterministic Erlang builds remove full system paths from debug information
      # among other things to keep builds more reproducible. See their docs for more:
      # https://www.erlang.org/doc/man/compile
      erlangDeterministicBuilds ? true,

      enableHex ? true,
      ...
    }@args:
    {
      name = "erlang${erlang.version}-${args.name}-${finalAttrs.version}";

      env = {
        ERL_COMPILER_OPTIONS =
          let
            options = erlangCompilerOptions ++ lib.optionals erlangDeterministicBuilds [ "deterministic" ];
          in
          "[${lib.concatStringsSep "," options}]";

        MIX_ENV = mixEnv;
        MIX_TARGET = mixTarget;
        MIX_BUILD_PREFIX = (if mixTarget == "host" then "" else "${mixTarget}_") + "${mixEnv}";
        MIX_DEBUG = if enableDebugInfo then 1 else 0;
        HEX_OFFLINE = 1;

        LANG = if stdenv.hostPlatform.isLinux then "C.UTF-8" else "C";
        LC_CTYPE = if stdenv.hostPlatform.isLinux then "C.UTF-8" else "UTF-8";

        # some hooks need name-version, but we've overridden name above for the nix package
        beamModuleName = args.name;
      }
      // (args.env or { });

      __structuredAttrs = true;
      strictDeps = true;

      __darwinAllowLocalNetworking = true;

      # add to ERL_LIBS so other modules can find at runtime.
      # http://erlang.org/doc/man/code.html#code-path
      # Mix also searches the code path when compiling with the --no-deps-check flag
      # This is used by package builders such as mixRelease
      setupHook = writeText "setupHook.sh" ''
        addToSearchPath ERL_LIBS "$1/lib/erlang/lib"
      '';

      nativeBuildInputs =
        (args.nativeBuildInputs or [ ])
        ++ [
          erlang
          elixir

          beamCopySourceHook
          beamModuleInstallHook
          mixBuildDirHook
          mixCompileHook
          mixAppConfigPatchHook
        ]
        ++ lib.optionals enableHex [
          hex
        ];

      propagatedBuildInputs = (args.propagatedBuildInputs or [ ]) ++ beamDeps;

      passthru = (args.passthru or { }) // {
        inherit beamDeps;
      };
    }
    // lib.optionalAttrs (args.name == "castore") {
      postPatch = (args.postPatch or "") + ''
        cp ${cacert}/etc/ssl/certs/ca-bundle.crt priv/cacerts.pem
      '';
    }

```
