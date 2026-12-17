---
source: cairns/nix-cli-flake-init.md
tags: [nix-ref-generated, nix-ref-cli, nix-flake-init]
type: reference
status: active
verified: 2026-12-08
---

> nix flake init -- create a flake in the current directory from a template

# nix flake init

`nix flake init `

create a flake in the current directory from a template

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## flags

- `--default-flake-schemas` *flake-ref*: The URL of the flake providing default flake schema definitions. [only: determinate 3.24.5-main.59ec5e4]
- `--template` / `-t` *template*: The template to use.

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Create a flake using the default template:

  ```console
  # nix flake init
  ```

* List available templates:

  ```console
  # nix flake show templates
  ```

* Create a flake from a specific template:

  ```console
  # nix flake init -t templates#simpleContainer
  ```

# Description

This command creates a flake in the current directory by copying the
files of a template. It will not overwrite existing files. The default
template is `templates#templates.default`, but this can be overridden
using `-t`.

# Template definitions

A flake can declare templates through its `templates` output
attribute. A template has the following attributes:

* `description`: A one-line description of the template, in CommonMark
  syntax.

* `path`: The path of the directory to be copied.

* `welcomeText`: A block of markdown text to display when a user initializes a
  new flake based on this template.


Here is an example:

```
outputs = { self }: {

  templates.rust = {
    path = ./rust;
    description = "A simple Rust/Cargo project";
    welcomeText = ''
      # Simple Rust/Cargo Template
      ## Intended usage
      The intended usage of this flake is...

      ## More info
      - [Rust language](https://www.rust-lang.org/)
      - [Rust on the NixOS Wiki](https://wiki.nixos.org/wiki/Rust)
      - ...
    '';
  };

  templates.default = self.templates.rust;
}
```

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* Create a flake using the default template:

  ```console
  # nix flake init
  ```

* List available templates:

  ```console
  # nix flake show templates
  ```

* Create a flake from a specific template:

  ```console
  # nix flake init -t templates#simpleContainer
  ```

# Description

This command creates a flake in the current directory by copying the
files of a template. It will not overwrite existing files. The default
template is `templates#templates.default`, but this can be overridden
using `-t`.

# Template definitions

A flake can declare templates through its `templates` output
attribute. A template has two attributes:

* `description`: A one-line description of the template, in CommonMark
  syntax.

* `path`: The path of the directory to be copied.

* `welcomeText`: A block of markdown text to display when a user initializes a
  new flake based on this template.


Here is an example:

```
outputs = { self }: {

  templates.rust = {
    path = ./rust;
    description = "A simple Rust/Cargo project";
    welcomeText = ''
      # Simple Rust/Cargo Template
      ## Intended usage
      The intended usage of this flake is...

      ## More info
      - [Rust language](https://www.rust-lang.org/)
      - [Rust on the NixOS Wiki](https://nixos.wiki/wiki/Rust)
      - ...
    '';
  };

  templates.default = self.templates.rust;
}
```

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flake]]
