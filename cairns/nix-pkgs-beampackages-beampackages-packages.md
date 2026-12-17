+++
name = "nix-pkgs-beampackages-beampackages-packages"
description = "pkgs.beamPackages.beamPackages.packages -- packages pkgs.beamPackages.beamPackages.packages Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-beampackages-beampackages-packages", "pkgs-beampackages-packages"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.beamPackages.beamPackages.packages

source: https://noogle.dev/f/pkgs/beamPackages/beamPackages/packages/ (fetched 2026-12-08T03:57:09Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.beamPackages.packages`

### packages

## pkgs.beamPackages.beamPackages.packages

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.beamPackages.packages

### Implementation

The following is the current implementation of this function.

```
self:
    let
      inherit (self) callPackage;
    in
    {
      inherit erlang;
      beamPackages = self;

      inherit (callPackage ../tools/build-managers/rebar3 { }) rebar3 rebar3WithPlugins;
      rebar = callPackage ../tools/build-managers/rebar { };

      pc = callPackage ./pc { };
      rebar3-proper = callPackage ./rebar3-proper { };
      rebar3-nix = callPackage ./rebar3-nix { };

      fetchHex = callPackage ./fetch-hex.nix { };

      fetchRebar3Deps = callPackage ./fetch-rebar-deps.nix { };
      rebar3Relx = callPackage ./rebar3-release.nix { };

      buildRebar3 = callPackage ./build-rebar3.nix { };
      buildErlangMk = callPackage ./build-erlang-mk.nix { };
      buildMix = callPackage ./build-mix.nix { };
      fetchMixDeps = callPackage ./fetch-mix-deps.nix { };
      mixRelease = callPackage ./mix-release.nix { };

      erlfmt = callPackage ./erlfmt { };
      elvis-erlang = callPackage ./elvis-erlang { };

      # BEAM-based languages.
      elixir = self.elixir_1_18;

      elixir_1_20 = callPackage ../interpreters/elixir/1.20.nix {
        debugInfo = true;
      };

      elixir_1_19 = callPackage ../interpreters/elixir/1.19.nix {
        debugInfo = true;
      };

      elixir_1_18 = callPackage ../interpreters/elixir/1.18.nix {
        debugInfo = true;
      };

      elixir_1_17 = callPackage ../interpreters/elixir/1.17.nix {
        debugInfo = true;
      };

      # Remove old versions of elixir, when the supports fades out:
      # https://hexdocs.pm/elixir/compatibility-and-deprecations.html

      ex_doc = callPackage ./ex_doc { };

      elixir-ls = callPackage ./elixir-ls { };
      expert = callPackage ./expert { };

      lfe = callPackage ../interpreters/lfe { };

      livebook = callPackage ./livebook { };

      # Non hex packages. Examples how to build Rebar/Mix packages with and
      # without helper functions buildRebar3 and buildMix.
      hex = callPackage ./hex { };

      inherit (pkgs.callPackages ./hooks { })
        beamCopySourceHook
        beamModuleInstallHook
        mixAppConfigPatchHook
        mixBuildDirHook
        mixCompileHook
        mixDepsCompileHook
        mixEscriptSetupHook
        mixFodDepsSetupHook
        mixNixDepsSetupHook
        mixReleaseSetupHook
        rebar3CompileHook
        rebarDevendorPatchHook
        ;

    }
    // lib.optionalAttrs config.allowAliases {
      extend = throw ''
        'beamPackages.extend' has been replaced by 'beamPackages.overrideScope'

        See examples at https://nixos.org/manual/nixpkgs/unstable/#sec-beam
      ''; # added 2026-08-24
      webdriver = throw "'beamPackages.webdriver' has been removed."; # added 2026-07-29
    }

```
