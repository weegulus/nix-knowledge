---
source: cairns/nixpkgs-man-build-helpers-testers-tester-modularservicecompliance-inputs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-tester-modularservicecompliance-inputs

> nixpkgs manual, build-helpers/testers.chapter.md: Inputs -- `evalConfig` (function) : `{ services } -> { config; checkDrv; }`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tester-modularServiceCompliance-inputs

### Inputs {#tester-modularServiceCompliance-inputs}

`evalConfig` (function)

: `{ services } -> { config; checkDrv; }`.
  Function to evaluate the given services in the integration's full context.
  This function is called for evaluation checks on configurations that will not be run.
  - Input `services` is an attrset of modular service configurations. These should be used verbatim.
  - Output attribute `config` is the resulting evaluated services attrset (e.g., the value of the `system.services` option in NixOS).
    This attribute must be available even if `checkDrv` would fail.
  - Output attribute `checkDrv` is a representative derivation whose existence and buildability prove the eval is sound (e.g., `system.build.toplevel` in NixOS, but could perhaps be more specific in the case of another process manager integration).
  - The generic tester only reads `config` and `checkDrv`. An integration may return additional attributes for its own integration-specific eval checks. Such extra attributes are optional.

`mkTest` (function)

: `{ name, services, testExe } -> derivation`.
  - Input `name` is a test name, suitable for use as a derivation name.
  - Input `services` is an attrset of modular service configurations, matching the structure of the integration's services option.
  - Input `testExe` is a store path to an executable that verifies the services.
  - Output: a derivation that runs the service manager with the provided configuration inputs and then calls `testExe` after starting the services. That executable must have access to `sharedDir`.

`sharedDir` (string)

: Path to a directory writable by service processes and readable by `testExe`.
  The integration must ensure this directory is available when the services and `testExe` run.

`callReload` (function)

: `path -> string`.
  Given a service's name `path` (the list of service names from the top-level service down to the target sub-service, e.g. `[ "reload" "inner" ]`), returns a shell command that reloads that service.
  The command is embedded in `testExe` and executed with sufficient privilege to reload the service (e.g. as root in the test VM).
  There is no manager-agnostic reload command, so every integration must provide this; the integration joins the `path` per its own unit-naming convention (the suite does not assume one).
  On NixOS the `path` dash-joins into the systemd unit name with a `.service` suffix, so the command is `systemctl reload ${lib.concatStringsSep "-" path}.service` (a top-level service is a single-element path `[ "svc" ]` -> `svc.service`; a nested sub-service `[ "parent" "child" ]` -> `parent-child.service`).

:::{.example #ex-modularServiceCompliance-nixos}

## Related cairns

- [[nix-reference]]
