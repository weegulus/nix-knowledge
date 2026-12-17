---
source: cairns/nixpkgs-man-hooks-installfonts-example-usage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-installfonts-example-usage

> nixpkgs manual, hooks/installFonts.section.md: Example Usage --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/installFonts.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installfonts-installfont-exampleusage

### Example Usage {#installfonts-installfont-exampleusage}

```nix
{
  nativeBuildInputs = [ installFonts ];

  postInstall = ''
    installFont svg $out/share/fonts/svg
  '';
}
```

## Related cairns

- [[nix-reference]]
