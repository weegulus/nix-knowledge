---
source: cairns/nixpkgs-man-build-helpers-special-makesetuphook-setup-hook-that-depends-on-the-hello-package-and-r-790ceb.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-makesetuphook-setup-hook-that-depends-on-the-hello-package-and-r-790ceb

> nixpkgs manual, build-helpers/special/makesetuphook.section.md: setup hook that depends on the hello package and runs hello and @shell@ is substituted with path to bash --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/makesetuphook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs.makeSetupHook-usage-example

### setup hook that depends on the hello package and runs hello and @shell@ is substituted with path to bash {#sec-pkgs.makeSetupHook-usage-example}

```nix
pkgs.makeSetupHook
  {
    name = "run-hello-hook";
    # Put dependencies here if they have hooks or necessary dependencies propagated
    # otherwise prefer direct paths to executables.
    propagatedBuildInputs = [
      pkgs.hello
      pkgs.cowsay
    ];
    substitutions = {
      shell = lib.getExe pkgs.bash;
      cowsay = lib.getExe pkgs.cowsay;
    };
  }
  (
    writeScript "run-hello-hook.sh" ''
      #!@shell@
      # the direct path to the executable has to be here because
      # this will be run when the file is sourced
      # at which point '$PATH' has not yet been populated with inputs
      @cowsay@ cow

      _printHelloHook() {
        hello
      }
      preConfigureHooks+=(_printHelloHook)
    ''
  )
```

## Related cairns

- [[nix-reference]]
