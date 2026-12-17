---
source: cairns/nixpkgs-man-hooks-mpi-check-hook.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-mpi-check-hook

> nixpkgs manual, hooks/mpi-check-hook.section.md: mpiCheckPhaseHook -- This hook can be used to setup a check phase that requires running a MPI application.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/mpi-check-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#setup-hook-mpi-check

#  mpiCheckPhaseHook {#setup-hook-mpi-check}


This hook can be used to setup a check phase that
requires running a MPI application. It detects the
present MPI implementation type and exports
the necessary environment variables to use
`mpirun` and `mpiexec` in a Nix sandbox.


Example:

```nix
{ mpiCheckPhaseHook, mpi, ... }:
{
  # ...

  nativeCheckInputs = [
    openssh
    mpiCheckPhaseHook
  ];
}
```

## Related cairns

- [[nix-reference]]
