+++
name = "nixpkgs-man-hooks-postgresql-test-hook"
description = "nixpkgs manual, hooks/postgresql-test-hook.section.md: `postgresqlTestHook` -- This hook starts a PostgreSQL server during the `checkPhase`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/postgresql-test-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-postgresqlTestHook

# `postgresqlTestHook` {#sec-postgresqlTestHook}

This hook starts a PostgreSQL server during the `checkPhase`. Example:

```nix
{
  stdenv,
  postgresql,
  postgresqlTestHook,
}:
stdenv.mkDerivation {

  # ...

  nativeCheckInputs = [
    postgresql
    postgresqlTestHook
  ];
}
```

If you use a custom `checkPhase`, remember to add the `runHook` calls:
```nix
checkPhase ''
  runHook preCheck

  # ... your tests

  runHook postCheck
''
```
