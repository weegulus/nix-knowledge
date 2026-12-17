---
source: cairns/nixos-man-configuration-mattermost-using-mattermost-plugins.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-mattermost-using-mattermost-plugins

> NixOS manual, configuration/mattermost.chapter.md: Using Mattermost plugins -- You can configure Mattermost plugins by either using prebuilt binaries or by building your own.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/mattermost.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-mattermost-plugins

## Using Mattermost plugins {#sec-mattermost-plugins}

You can configure Mattermost plugins by either using prebuilt binaries or by
building your own. We test building and using plugins in the NixOS test suite.

Mattermost plugins are tarballs containing a system-specific statically linked
Go binary and webapp resources.

Here is an example with a prebuilt plugin tarball:

```nix
{
  services.mattermost = {
    plugins = with pkgs; [
      # todo
      # 0.7.1
      # https://github.com/mattermost/mattermost-plugin-todo/releases/tag/v0.7.1
      (fetchurl {
        # Note: Don't unpack the tarball; the NixOS module will repack it for you.
        url = "https://github.com/mattermost-community/mattermost-plugin-todo/releases/download/v0.7.1/com.mattermost.plugin-todo-0.7.1.tar.gz";
        hash = "sha256-P+Z66vqE7FRmc2kTZw9FyU5YdLLbVlcJf11QCbfeJ84=";
      })
    ];
  };
}
```

Once the plugin is installed and the config rebuilt, you can enable this plugin
in the System Console.

## Related cairns

- [[nix-reference]]
