---
source: cairns/nixpkgs-man-hooks-installshellfiles-example-usage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-installshellfiles-example-usage

> nixpkgs manual, hooks/installShellFiles.section.md: Example Usage --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/installShellFiles.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installshellfiles-installbin-exampleusage

### Example Usage {#installshellfiles-installbin-exampleusage}

```nix
{
  nativeBuildInputs = [ installShellFiles ];

  # Sometimes the file has an undesirable name. It should be renamed before
  # being installed via installBin
  postInstall = ''
    mv a.out delmar
    installBin foobar delmar
  '';
}
```

## Related cairns

- [[nix-reference]]
