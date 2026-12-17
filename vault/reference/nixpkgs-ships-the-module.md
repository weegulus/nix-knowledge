---
source: cairns/nixpkgs-ships-the-module.md
tags: [nixos, modules, module-list, nixpkgs, flake, imports, option-conflict]
type: reference
status: migrated
verified: 2026-08-31
---

# nixpkgs-ships-the-module

> Before importing an upstream flake's nixosModule, check nixos/modules/module-list.nix. If nixpkgs already ships the same module it is ALREADY loaded, and importing declares the option twice: 'The option X is already declared in Y'. The fix is usually not disabledModules; it is to drop the import and set `package =` on the module you already have.

Measurement basis (2026-08-31): the duplicate-declaration error was reproduced in a NixOS evaluation. The module's entry in `nixos/modules/module-list.nix` was confirmed in the pinned nixpkgs, and the fix was confirmed to evaluate by producing a toplevel drvPath and reading back the resulting config values. The module in question belonged to a small tool that had landed in nixpkgs; it is referred to here as `<name>`.

## The failure

The raw failure has this shape:

```
error: The option `programs.<name>.enable' in
`<nixpkgs>/nixos/modules/programs/<name>.nix'
is already declared in `<your module file>'.
```

The cause: a module did `imports = [ ... inputs.<flake>.nixosModules.default ];`, but nixpkgs already ships its own `programs.<name>` module, and it is in the default module list as `./programs/<name>.nix`.

`module-list.nix` is unconditional. Every NixOS eval loads every module in it. So `programs.<name>.*` is already declared before anything in the configuration runs, and the flake's module declares the same option namespace a second time. The module system rejects duplicate `options` declarations.

The error message reads backwards: it names the nixpkgs file as the offender and the configuration file as where it is "already declared". The reason is that the flake module is anonymous when imported, so it gets attributed to the importing file, and it happened to win the race to declare.

## The fix is almost never `disabledModules`

Two ways out:

1. `disabledModules = [ "programs/<name>.nix" ];` then import the flake module. This has more moving parts, and you inherit whatever the upstream module does.
2. **Drop the import entirely and configure the module you already have.** The nixpkgs module exposes `package = lib.mkPackageOption pkgs "<name>" { }`, a normal `types.package` with a default you can override, for example `programs.<name>.package = inputs.<flake>.packages.${pkgs.stdenv.hostPlatform.system}.default;` alongside `programs.<name>.enable = true;`.

Option 2 is strictly better here: you get the option interface, you keep your own pinned build instead of silently dropping to whatever rev nixpkgs packages (see [[version-attr-is-not-the-rev]]), your flake pin stays load-bearing instead of becoming dead weight, and there is no collision.

Before assuming the flake module does something special, compare the two `config` bodies. In the case measured they were behaviourally identical (`enable` adds `cfg.package` to `environment.systemPackages`, and one option set a session variable via `environment.sessionVariables`). The only real difference was the `package` default.

## Check before importing, not after

"The module file exists in the pinned nixpkgs" and "the module is not already loaded" are different claims, and only the second decides whether the import is safe. It takes one line to check.

**The check, whenever you are about to `imports` an upstream nixosModule:**

```
rg -n "<name>.nix" $NIXPKGS/nixos/modules/module-list.nix
```

A hit means do not import. Configure it, and override `package` if you need your own build.

Corollary for third-party flakes generally: a project that has landed in nixpkgs will often ship BOTH its own `nixosModules.default` and an upstreamed nixpkgs module, and the upstream one wins by default because `module-list.nix` always loads. This will get more common as more tools get packaged.

## Related cairns

- [[version-attr-is-not-the-rev]]
