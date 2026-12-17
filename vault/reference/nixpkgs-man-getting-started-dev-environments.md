---
source: cairns/nixpkgs-man-getting-started-dev-environments.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-getting-started-dev-environments

> nixpkgs manual, getting-started/dev-environments.md: Dev environments -- Create a `shell.nix` with the following:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/getting-started/dev-environments.md`
url: https://nixos.org/manual/nixpkgs/unstable/#dev-environments

# Dev environments {#dev-environments}

Create a `shell.nix` with the following:

```nix
# shell.nix
let
  nixpkgs = fetchTarball "https://channels.nixos.org/nixos-unstable/nixexprs.tar.zst";
  pkgs = import nixpkgs { };
in
pkgs.mkShell {
  packages = [ pkgs.python3 ];
  shellHook = ''
    echo "Welcome in my nix shell"
  '';
}
```

run

```sh
nix-shell
```

This activates your `shell.nix` and you should see:

```sh
unpacking 'https://channels.nixos.org/nixos-unstable/nixexprs.tar.zst' into the Git cache...
Welcome in your nix shell
```

python3 is available

```sh
$ python3 --version
```

To leave the shell

```bash
ctrl+D
```

:::{.note}
You should use [pinned nixpkgs](https://nix.dev/guides/recipes/dependency-management.html).
The example used `unstable` here for demonstration purposes only
:::

For further information check out [nix-shell](https://nix.dev/manual/nix/stable/command-ref/nix-shell)

## Related cairns

- [[nix-reference]]
