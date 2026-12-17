+++
name = "nix-setting-plugin-files"
description = "nix.conf setting plugin-files -- A list of plugin files to be loaded by Nix."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-plugin-files"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: plugin-files

`plugin-files = ...` in nix.conf, `--plugin-files` / `--option plugin-files ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `[]` |  |
| nix 2.36.0 | yes | `[]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `[]` |  |
| lix 2.95.4 | yes | `[]` |  |
| lix 2.96.0 | yes | `[]` |  |
| manix 2.37.0pre-5cc4538 | yes | `[]` |  |
| nixdram 2.36.0-4 | yes | `[]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `[]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A list of plugin files to be loaded by Nix. Each of these files is
dlopened by Nix. If they contain the symbol `nix_plugin_entry()`,
this symbol is called. Alternatively, they can affect execution
through static initialization. In particular, these plugins may construct
static instances of RegisterPrimOp to add new primops or constants to the
expression language, RegisterStoreImplementation to add new store
implementations, RegisterCommand to add new subcommands to the `nix`
command, and RegisterSetting to add new nix config settings. See the
constructors for those types for more details.

Warning! These APIs are inherently unstable and may change from
release to release.

Since these files are loaded into the same address space as Nix
itself, they must be DSOs compatible with the instance of Nix
running at the time (i.e. compiled against the same headers, not
linked to any incompatible libraries). They should not be linked to
any Nix libraries directly, as those are already available at load
time.

If an entry in the list is a directory, all files in the directory
are loaded as plugins (non-recursively).

## doc (lix 2.95.4, lix 2.96.0)

A list of plugin files to be loaded by Lix.

Each of these files will be `dlopen`ed by Lix, allowing them to affect execution by registering various entities in Lix.
After the plugins are loaded, they will have the function within them with signature `extern "C" void nix_plugin_entry(void)` called if it is defined.

If an entry in the list is a directory, all files in the directory are loaded as plugins (non-recursively).

FIXME(jade): We should provide a `nix_plugin_finalize()` that gets called at some point in teardown for use cases like nix-otel which need to be able to cleanup, flush things to network, etc, on exit without having to do that from life-after-main().

In particular, these plugins may:
- Add new primops or constants to the expression language by calling `PluginPrimOps::add`.
- Add new store implementations with `StoreImplementations::add`.
- Construct static instances of `GlobalConfig::Register` to add new config options.

See the documentation for those symbols for more details.
Note all the FIXMEs above: Lix is removing its usages of static initializers, see <https://git.lix.systems/lix-project/lix/issues/359>.

Warning! These APIs are inherently unstable and may change in minor versions.
It's recommended to, if you *are* relying on Lix's unstable C++ API, develop against Lix `main`, run `main` yourself, and be active in Lix development.

Since these files are loaded into the same address space as Lix itself, they must be DSOs compatible with the instance of Lix running at the time (i.e. compiled against the same headers, not linked to any incompatible libraries, produced by the same nixpkgs).

It's recommended that this setting *not* be used in `nix.conf` since it is almost always the case that there are multiple versions of the Nix implementation on a machine.
In particular, CppNix (still true in 2.26 as of this writing) considers plugin load failure to be a hard error unlike Lix (since pre-2.90), which means that putting `plugin-files` in `nix.conf` causes random `nix` execution failures.
Prefer instead to wrap the `nix` command using either the `NIX_CONFIG` environment variable or `--option plugin-files`.

Plugins should not be linked to any Lix libs directly, as those will be available already at load time (FIXME: is it an actual problem if they are, assuming that there are not version mismatches?).

## doc (manix 2.37.0pre-5cc4538)

A list of plugin files to be loaded by Nix. Each of these files is
dlopened by Nix. If they contain the symbol `nix_plugin_entry()`,
this symbol is called. Alternatively, they can affect execution
through static initialization. In particular, these plugins may construct
static instances of RegisterPrimOp to add new primops or constants to the
expression language, RegisterStoreImplementation to add new store
implementations, RegisterCommand to add new subcommands to the `nix`
command, and RegisterSetting to add new nix config settings. See the
constructors for those types for more details.

Plugins should prefer to use the C bindings, which expose a stable ABI
and look up necessary functions via `dlsym`.

The C++ API is unstable and is not ABI compatible even across patch releases.

Since these files are loaded into the same address space as Nix
itself, they must be DSOs compatible with the instance of Nix
running at the time (i.e. compiled against the same headers, not
linked to any incompatible libraries). They should not be linked to
any Nix libraries directly, as those are already available at load
time.

If an entry in the list is a directory, all files in the directory
are loaded as plugins (non-recursively).
