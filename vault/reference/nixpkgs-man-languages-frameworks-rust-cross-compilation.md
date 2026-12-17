---
source: cairns/nixpkgs-man-languages-frameworks-rust-cross-compilation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-rust-cross-compilation

> nixpkgs manual, languages-frameworks/rust.section.md: Cross compilation -- By default, Rust packages are compiled for the host platform, just like any other package is.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/rust.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#cross-compilation

### Cross compilation {#cross-compilation}

By default, Rust packages are compiled for the host platform, just like any
other package is. The `--target` passed to Rust tools is computed from this.
By default, it takes the `stdenv.hostPlatform.config` and replaces components
where they are known to differ. But there are ways to customize the argument:

 - To choose a different target by name, define
   `stdenv.hostPlatform.rust.rustcTargetSpec` as that name (a string), and that
   name will be used instead.

   For example:

   ```nix
   import <nixpkgs> {
     crossSystem = (import <nixpkgs/lib>).systems.examples.armhf-embedded // {
       rust.rustcTargetSpec = "thumbv7em-none-eabi";
     };
   }
   ```

   will result in:

   ```shell
   --target thumbv7em-none-eabi
   ```

 - To pass a completely custom target, define
   `stdenv.hostPlatform.rust.rustcTargetSpec` with the path to the custom
   target specification JSON file.

   Note that some tools like Cargo and some crates like `cc` make use of the
   file name of the target JSON.  Therefore, do not use
   `./path/to/target-spec.json` directly, because it will be renamed by Nix.
   Instead, place it a directory and use `"${./path/to/dir}/target-spec.json"`.
   The directory should contain only this one file, to avoid unrelated changes
   causing unnecessary rebuilds.

   For example:

   ```nix
   import <nixpkgs> {
     crossSystem = {
       config = "mips64el-unknown-linux-gnuabi64";
       # gcc = ...; # Config for C compiler omitted
       rust.rustcTargetSpec = "${./rust}/mips64el_mips3-unknown-linux-gnuabi64.json";
     };
   }
   ```

   will result in:

   ```shell
   --target /nix/store/...-rust/mips64el_mips3-unknown-linux-gnuabi64.json
   ```

## Related cairns

- [[nix-reference]]
