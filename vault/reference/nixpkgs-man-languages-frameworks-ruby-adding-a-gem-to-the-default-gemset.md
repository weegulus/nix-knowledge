---
source: cairns/nixpkgs-man-languages-frameworks-ruby-adding-a-gem-to-the-default-gemset.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-ruby-adding-a-gem-to-the-default-gemset

> nixpkgs manual, languages-frameworks/ruby.section.md: Adding a gem to the default gemset -- Now that you know how to get a working Ruby environment with Nix, it's time to go forward and start actually developing with Ruby.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/ruby.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#adding-a-gem-to-the-default-gemset

### Adding a gem to the default gemset {#adding-a-gem-to-the-default-gemset}

Now that you know how to get a working Ruby environment with Nix, it's time to go forward and start actually developing with Ruby. We will first have a look at how Ruby gems are packaged on Nix. Then, we will look at how you can use development mode with your code.

All gems in the standard set are automatically generated from a single `Gemfile`. The dependency resolution is done with `bundler` and makes it more likely that all gems are compatible with each other.

To add a new gem to nixpkgs, you can put it into the `/pkgs/development/ruby-modules/with-packages/Gemfile` and run `./maintainers/scripts/update-ruby-packages`.

To test that it works, you can then try using the gem with:

```shell
NIX_PATH=nixpkgs=$PWD nix-shell -p "ruby.withPackages (ps: with ps; [ name-of-your-gem ])"
```

To check the gems for any security vulnerabilities, run `./maintainers/scripts/audit-ruby-packages/audit-ruby-packages.bash`.

## Related cairns

- [[nix-reference]]
