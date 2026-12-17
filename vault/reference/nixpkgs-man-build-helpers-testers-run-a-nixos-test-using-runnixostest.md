---
source: cairns/nixpkgs-man-build-helpers-testers-run-a-nixos-test-using-runnixostest.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-run-a-nixos-test-using-runnixostest

> nixpkgs manual, build-helpers/testers.chapter.md: Run a NixOS test using `runNixOSTest` --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Run a NixOS test using `runNixOSTest`

```nix
pkgs.testers.runNixOSTest (
  { lib, ... }:
  {
    name = "hello";
    nodes.machine =
      { pkgs, ... }:
      {
        environment.systemPackages = [ pkgs.hello ];
      };
    testScript = ''
      machine.succeed("hello")
    '';
  }
)
```

:::

## Related cairns

- [[nix-reference]]
