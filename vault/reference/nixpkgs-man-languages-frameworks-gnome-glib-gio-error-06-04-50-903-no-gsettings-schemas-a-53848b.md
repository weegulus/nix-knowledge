---
source: cairns/nixpkgs-man-languages-frameworks-gnome-glib-gio-error-06-04-50-903-no-gsettings-schemas-a-53848b.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-gnome-glib-gio-error-06-04-50-903-no-gsettings-schemas-a-53848b

> nixpkgs manual, languages-frameworks/gnome.section.md: `GLib-GIO-ERROR : 06:04:50.903: No GSettings schemas are installed on the system` -- There are no schemas available in `XDG_DATA_DIRS`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/gnome.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-gnome-common-issues-no-schemas

### `GLib-GIO-ERROR **: 06:04:50.903: No GSettings schemas are installed on the system` {#ssec-gnome-common-issues-no-schemas}

There are no schemas available in `XDG_DATA_DIRS`. Temporarily add a random package containing schemas like `gsettings-desktop-schemas` to `buildInputs`. [`glib`](#ssec-gnome-hooks-glib) and [`wrapGApps*`](#ssec-gnome-hooks-wrapgappshook) setup hooks will take care of making the schemas available to application and you will see the actual missing schemas with the [next error](#ssec-gnome-common-issues-missing-schema). Or you can try looking through the source code for the actual schemas used.

## Related cairns

- [[nix-reference]]
