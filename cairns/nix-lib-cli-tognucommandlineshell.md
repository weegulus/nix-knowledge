+++
name = "nix-lib-cli-tognucommandlineshell"
description = "lib.cli.toGNUCommandLineShell -- Automatically convert an attribute set to command-line options."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-cli-tognucommandlineshell"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.cli.toGNUCommandLineShell

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/cli.nix:58` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/cli/toGNUCommandLineShell/

Automatically convert an attribute set to command-line options.

This helps protect against malformed command lines and also to reduce
boilerplate related to command-line construction for simple use cases.

`toGNUCommandLineShell` returns an escaped shell string.

# Inputs

`options`

: How to format the arguments, see `toGNUCommandLine`

`attrs`

: The attributes to transform into arguments.

# Examples

:::{.example}
## `lib.cli.toGNUCommandLineShell` usage example

```nix
cli.toGNUCommandLineShell {} {
  data = builtins.toJSON { id = 0; };
  X = "PUT";
  retry = 3;
  retry-delay = null;
  url = [ "https://example.com/foo" "https://example.com/bar" ];
  silent = false;
  verbose = true;
}
=> "'-X' 'PUT' '--data' '{\"id\":0}' '--retry' '3' '--url' 'https://example.com/foo' '--url' 'https://example.com/bar' '--verbose'";
```

:::
