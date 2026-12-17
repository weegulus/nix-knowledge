+++
name = "nix-setting-builders"
description = "nix.conf setting builders -- A semicolon- or newline-separated list of build machines."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-builders"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: builders

`builders = ...` in nix.conf, `--builders` / `--option builders ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `(machine dependent)` |  |
| nix 2.36.0 | yes | `(machine dependent)` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `(machine dependent)` |  |
| lix 2.95.4 | yes | `"@/etc/nix/machines"` |  |
| lix 2.96.0 | yes | `"@/etc/nix/machines"` |  |
| manix 2.37.0pre-5cc4538 | yes | `(machine dependent)` |  |
| nixdram 2.36.0-4 | yes | `(machine dependent)` |  |
| nixsuper 2.35.0pre-b327961 | yes | `(machine dependent)` |  |

## doc (nix 2.35.6+jobserver (live), determinate 3.24.5-main.59ec5e4)

A semicolon- or newline-separated list of build machines.

In addition to the [usual ways of setting configuration options](https://nix.dev/manual/nix/latest/command-ref/conf-file.html), the value can be read from a file by prefixing its absolute path with `@`.

> **Example**
>
> This is the default setting:
>
> ```
> builders = @/etc/nix/machines
> ```

Each machine specification consists of the following elements, separated by spaces.
Only the first element is required.
To leave a field at its default, set it to `-`.

1. The URI of the remote store in the format `ssh://[username@]hostname[:port]`.

   > **Example**
   >
   > `ssh://nix@mac`

   For backward compatibility, `ssh://` may be omitted.
   The hostname may be an alias defined in `~/.ssh/config`.

2. A comma-separated list of [Nix system types](https://nix.dev/manual/nix/latest/development/building.html#system-type).
   If omitted, this defaults to the local platform type.

   > **Example**
   >
   > `aarch64-darwin`

   It is possible for a machine to support multiple platform types.

   > **Example**
   >
   > `i686-linux,x86_64-linux`

3. The SSH identity file to be used to log in to the remote machine.
   If omitted, SSH uses its regular identities.

   > **Example**
   >
   > `/home/user/.ssh/id_mac`

4. The maximum number of builds that Nix executes in parallel on the machine.
   Typically this should be equal to the number of CPU cores.

5. The “speed factor”, indicating the relative speed of the machine as a positive integer or decimal number.
   If there are multiple machines of the right type, Nix prefers the fastest, taking load into account.

6. A comma-separated list of supported [system features](#conf-system-features).

   A machine is only used to build a derivation if all the features in the derivation's [`requiredSystemFeatures`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-requiredSystemFeatures) attribute are supported by that machine.

7. A comma-separated list of required [system features](#conf-system-features).

   A machine is only used to build a derivation if all of the machine’s required features appear in the derivation’s [`requiredSystemFeatures`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-requiredSystemFeatures) attribute.

8. The (base64-encoded) public host key of the remote machine.
   If omitted, SSH uses its regular `known_hosts` file.

   The value for this field can be obtained via `base64 -w0`.

> **Example**
>
> Multiple builders specified on the command line:
>
> ```console
> --builders 'ssh://mac x86_64-darwin ; ssh://beastie x86_64-freebsd'
> ```

> **Example**
>
> This specifies several machines that can perform `i686-linux` builds:
>
> ```
> nix@scratchy.labs.cs.uu.nl i686-linux /home/nix/.ssh/id_scratchy 8 1 kvm
> nix@itchy.labs.cs.uu.nl    i686-linux /home/nix/.ssh/id_scratchy 8 2
> nix@poochie.labs.cs.uu.nl  i686-linux /home/nix/.ssh/id_scratchy 1 2 kvm benchmark
> ```
>
> However, `poochie` only builds derivations that have the attribute
>
> ```nix
> requiredSystemFeatures = [ "benchmark" ];
> ```
>
> or
>
> ```nix
> requiredSystemFeatures = [ "benchmark" "kvm" ];
> ```
>
> `itchy` cannot do builds that require `kvm`, but `scratchy` does support such builds.
> For regular builds, `itchy` is preferred over `scratchy` because it has a higher speed factor.

For Nix to use substituters, the calling user must be in the [`trusted-users`](#conf-trusted-users) list.

> **Note**
>
> A build machine must be accessible via SSH and have Nix installed.
> `nix` must be available in `$PATH` for the user connecting over SSH.

> **Warning**
>
> If you are building via the Nix daemon (default), the Nix daemon user account on the local machine (that is, `root`) requires access to a user account on the remote machine (not necessarily `root`).
>
> If you can’t or don’t want to configure `root` to be able to access the remote machine, set [`store`](#conf-store) to any [local store](https://nix.dev/manual/nix/latest/store/types/local-store.html), e.g. by passing `--store /tmp` to the command on the local machine.

To build only on remote machines and disable local builds, set [`max-jobs`](#conf-max-jobs) to 0.

If you want the remote machines to use substituters, set [`builders-use-substitutes`](#conf-builders-use-substitutes) to `true`.

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

A semicolon- or newline-separated list of build machines.

In addition to the [usual ways of setting configuration options](https://nix.dev/manual/nix/latest/command-ref/conf-file.html), the value can be read from a file by prefixing its absolute path with `@`.

> **Example**
>
> This is the default setting:
>
> ```
> builders = @/etc/nix/machines
> ```

Each machine specification consists of the following elements, separated by spaces.
Only the first element is required.
To leave a field at its default, set it to `-`.

1. The URI of the remote store in the format `ssh://[username@]hostname[:port]`.

   > **Example**
   >
   > `ssh://nix@mac`

   For backward compatibility, `ssh://` may be omitted.
   The hostname may be an alias defined in `~/.ssh/config`.

2. A comma-separated list of [Nix system types](https://nix.dev/manual/nix/latest/development/building.html#system-type).
   If omitted, this defaults to the local platform type.

   > **Example**
   >
   > `aarch64-darwin`

   It is possible for a machine to support multiple platform types.

   > **Example**
   >
   > `i686-linux,x86_64-linux`

3. The SSH identity file to be used to log in to the remote machine.
   If omitted, SSH uses its regular identities.

   > **Example**
   >
   > `/home/user/.ssh/id_mac`

4. The maximum number of builds that Nix executes in parallel on the machine.
   Typically this should be equal to the number of CPU cores.

5. The “speed factor”, indicating the relative speed of the machine as a positive integer or decimal number.
   If there are multiple machines of the right type, Nix prefers the fastest, taking load into account.

6. A comma-separated list of supported [system features](#conf-system-features).

   A machine is only used to build a derivation if all the features in the derivation's [`requiredSystemFeatures`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-requiredSystemFeatures) attribute are supported by that machine.

7. A comma-separated list of required [system features](#conf-system-features).

   A machine is only used to build a derivation if all of the machine’s required features appear in the derivation’s [`requiredSystemFeatures`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-requiredSystemFeatures) attribute.

8. The (base64-encoded) public host key of the remote machine.
   If omitted, SSH uses its regular `known_hosts` file.

   The value for this field can be obtained via `base64 -w0`.

> **Example**
>
> Multiple builders specified on the command line:
>
> ```console
> --builders 'ssh://mac aarch64-darwin ; ssh://beastie x86_64-freebsd'
> ```

> **Example**
>
> This specifies several machines that can perform `i686-linux` builds:
>
> ```
> nix@scratchy.labs.cs.uu.nl i686-linux /home/nix/.ssh/id_scratchy 8 1 kvm
> nix@itchy.labs.cs.uu.nl    i686-linux /home/nix/.ssh/id_scratchy 8 2
> nix@poochie.labs.cs.uu.nl  i686-linux /home/nix/.ssh/id_scratchy 1 2 kvm benchmark
> ```
>
> However, `poochie` only builds derivations that have the attribute
>
> ```nix
> requiredSystemFeatures = [ "benchmark" ];
> ```
>
> or
>
> ```nix
> requiredSystemFeatures = [ "benchmark" "kvm" ];
> ```
>
> `itchy` cannot do builds that require `kvm`, but `scratchy` does support such builds.
> For regular builds, `itchy` is preferred over `scratchy` because it has a higher speed factor.

For Nix to use substituters, the calling user must be in the [`trusted-users`](#conf-trusted-users) list.

> **Note**
>
> A build machine must be accessible via SSH and have Nix installed.
> `nix` must be available in `$PATH` for the user connecting over SSH.

> **Warning**
>
> If you are building via the Nix daemon (default), the Nix daemon user account on the local machine (that is, `root`) requires access to a user account on the remote machine (not necessarily `root`).
>
> If you can’t or don’t want to configure `root` to be able to access the remote machine, set [`store`](#conf-store) to any [local store](https://nix.dev/manual/nix/latest/store/types/local-store.html), e.g. by passing `--store /tmp` to the command on the local machine.

To build only on remote machines and disable local builds, set [`max-jobs`](#conf-max-jobs) to 0.

If you want the remote machines to use substituters, set [`builders-use-substitutes`](#conf-builders-use-substitutes) to `true`.

## doc (lix 2.95.4, lix 2.96.0)

A semicolon-separated list of build machines.
For the exact format and examples, see [the manual chapter on remote builds](../advanced-topics/distributed-builds.md)

Defaults to `@$NIX_CONF_DIR/machines`.
The default shown below is only accurate when the value of `NIX_CONF_DIR` has not been overridden at build time or using the environment variable.

## doc (nixsuper 2.35.0pre-b327961)

A semicolon- or newline-separated list of build machines.

In addition to the [usual ways of setting configuration options](https://nix.dev/manual/nix/latest/command-ref/conf-file.html), the value can be read from a file by prefixing its absolute path with `@`.

> **Example**
>
> This is the default setting:
>
> ```
> builders = @/etc/nix/machines
> ```

Each machine specification consists of the following elements, separated by spaces.
Only the first element is required.
To leave a field at its default, set it to `-`.

1. The URI of the remote store in the format `ssh://[username@]hostname[:port]`.

   > **Example**
   >
   > `ssh://nix@mac`

   For backward compatibility, `ssh://` may be omitted.
   The hostname may be an alias defined in `~/.ssh/config`.

2. A comma-separated list of [Nix system types](https://nix.dev/manual/nix/latest/development/building.html#system-type).
   If omitted, this defaults to the local platform type.

   > **Example**
   >
   > `aarch64-darwin`

   It is possible for a machine to support multiple platform types.

   > **Example**
   >
   > `i686-linux,x86_64-linux`

3. The SSH identity file to be used to log in to the remote machine.
   If omitted, SSH uses its regular identities.

   > **Example**
   >
   > `/home/user/.ssh/id_mac`

4. The maximum number of builds that Nix executes in parallel on the machine.
   Typically this should be equal to the number of CPU cores.

5. The “speed factor”, indicating the relative speed of the machine as a positive integer.
   If there are multiple machines of the right type, Nix prefers the fastest, taking load into account.

6. A comma-separated list of supported [system features](#conf-system-features).

   A machine is only used to build a derivation if all the features in the derivation's [`requiredSystemFeatures`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-requiredSystemFeatures) attribute are supported by that machine.

7. A comma-separated list of required [system features](#conf-system-features).

   A machine is only used to build a derivation if all of the machine’s required features appear in the derivation’s [`requiredSystemFeatures`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-requiredSystemFeatures) attribute.

8. The (base64-encoded) public host key of the remote machine.
   If omitted, SSH uses its regular `known_hosts` file.

   The value for this field can be obtained via `base64 -w0`.

> **Example**
>
> Multiple builders specified on the command line:
>
> ```console
> --builders 'ssh://mac x86_64-darwin ; ssh://beastie x86_64-freebsd'
> ```

> **Example**
>
> This specifies several machines that can perform `i686-linux` builds:
>
> ```
> nix@scratchy.labs.cs.uu.nl i686-linux /home/nix/.ssh/id_scratchy 8 1 kvm
> nix@itchy.labs.cs.uu.nl    i686-linux /home/nix/.ssh/id_scratchy 8 2
> nix@poochie.labs.cs.uu.nl  i686-linux /home/nix/.ssh/id_scratchy 1 2 kvm benchmark
> ```
>
> However, `poochie` only builds derivations that have the attribute
>
> ```nix
> requiredSystemFeatures = [ "benchmark" ];
> ```
>
> or
>
> ```nix
> requiredSystemFeatures = [ "benchmark" "kvm" ];
> ```
>
> `itchy` cannot do builds that require `kvm`, but `scratchy` does support such builds.
> For regular builds, `itchy` is preferred over `scratchy` because it has a higher speed factor.

For Nix to use substituters, the calling user must be in the [`trusted-users`](#conf-trusted-users) list.

> **Note**
>
> A build machine must be accessible via SSH and have Nix installed.
> `nix` must be available in `$PATH` for the user connecting over SSH.

> **Warning**
>
> If you are building via the Nix daemon (default), the Nix daemon user account on the local machine (that is, `root`) requires access to a user account on the remote machine (not necessarily `root`).
>
> If you can’t or don’t want to configure `root` to be able to access the remote machine, set [`store`](#conf-store) to any [local store](https://nix.dev/manual/nix/latest/store/types/local-store.html), e.g. by passing `--store /tmp` to the command on the local machine.

To build only on remote machines and disable local builds, set [`max-jobs`](#conf-max-jobs) to 0.

If you want the remote machines to use substituters, set [`builders-use-substitutes`](#conf-builders-use-substitutes) to `true`.
