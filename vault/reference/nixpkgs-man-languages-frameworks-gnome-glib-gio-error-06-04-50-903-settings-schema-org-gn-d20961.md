---
source: cairns/nixpkgs-man-languages-frameworks-gnome-glib-gio-error-06-04-50-903-settings-schema-org-gn-d20961.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-gnome-glib-gio-error-06-04-50-903-settings-schema-org-gn-d20961

> nixpkgs manual, languages-frameworks/gnome.section.md: `GLib-GIO-ERROR : 06:04:50.903: Settings schema ‘org.gnome.foo’ is not installed` -- Package is missing some GSettings schemas.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/gnome.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-gnome-common-issues-missing-schema

### `GLib-GIO-ERROR **: 06:04:50.903: Settings schema ‘org.gnome.foo’ is not installed` {#ssec-gnome-common-issues-missing-schema}

Package is missing some GSettings schemas. You can find out the package containing the schema with `nix-locate org.gnome.foo.gschema.xml` and let the hooks handle the wrapping as [above](#ssec-gnome-common-issues-no-schemas).

## Related cairns

- [[nix-reference]]
