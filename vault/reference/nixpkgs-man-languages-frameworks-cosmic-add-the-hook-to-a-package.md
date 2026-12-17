---
source: cairns/nixpkgs-man-languages-frameworks-cosmic-add-the-hook-to-a-package.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-cosmic-add-the-hook-to-a-package

> nixpkgs manual, languages-frameworks/cosmic.section.md: Add the hook to a package -- Add the hook to `nativeBuildInputs`:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/cosmic.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-cosmic-libcosmic-app-hook

### Add the hook to a package {#ssec-cosmic-libcosmic-app-hook}

Add the hook to `nativeBuildInputs`:

```nix
{
  rustPlatform,
  fetchFromGitHub,
  libcosmicAppHook,
}:
rustPlatform.buildRustPackage (finalAttrs: {
  pname = "cosmic-ext-calculator";
  version = "0.2.1";

  src = fetchFromGitHub {
    owner = "cosmic-utils";
    repo = "calculator";
    tag = finalAttrs.version;
    hash = "sha256-t8xuM0B2eh2AbAhDgSOGapTwmmm9eC+wHsqwq4Jn5yU=";
  };

  cargoHash = "sha256-a4WckNyKXS71dT0uYbO7tUUmD0Dw8vSzrPp29O4aiAk=";

  nativeBuildInputs = [ libcosmicAppHook ];
})
```

The hook wraps every executable in the output, sets the search paths
libcosmic reads at runtime, and links the libraries that libcosmic and Iced load with `dlopen`.

## Related cairns

- [[nix-reference]]
