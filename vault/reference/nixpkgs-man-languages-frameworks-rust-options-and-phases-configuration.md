---
source: cairns/nixpkgs-man-languages-frameworks-rust-options-and-phases-configuration.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-rust-options-and-phases-configuration

> nixpkgs manual, languages-frameworks/rust.section.md: Options and phases configuration -- Actually, the overrides introduced in the previous section are more general.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/rust.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#options-and-phases-configuration

### Options and phases configuration {#options-and-phases-configuration}

Actually, the overrides introduced in the previous section are more
general. A number of other parameters can be overridden:

- The version of `rustc` used to compile the crate:

  ```nix
  (hello { }).override { rust = pkgs.rust; }
  ```

- Whether to build in release mode or debug mode (release mode by
  default):

  ```nix
  (hello { }).override { release = false; }
  ```

- Whether to print the commands sent to `rustc` when building
  (equivalent to `--verbose` in cargo:

  ```nix
  (hello { }).override { verbose = false; }
  ```

- Extra arguments to be passed to `rustc`:

  ```nix
  (hello { }).override { extraRustcOpts = "-Z debuginfo=2"; }
  ```

- Extra arguments passed to `rustc` when the crate is a proc-macro,
  replacing `extraRustcOpts`. Useful to keep instrumentation flags
  (sanitizers, coverage) off host dylibs. Defaults to `null`, which
  inherits `extraRustcOpts`:

  ```nix
  (myProcMacro { }).override { extraRustcOptsForProcMacro = [ ]; }
  ```

- The lint level cap passed to `rustc`. Defaults to `null`, which
  auto-resolves to `"allow"` (silences all lints) when `lints` is
  empty, or `"forbid"` (no cap) when `lints` is set. Because `rustc`
  only honours the first `--cap-lints` it receives, this cannot be
  changed via `extraRustcOpts`; use this attribute instead. Useful
  with `useClippy`, since clippy lints are also capped by this flag:

  ```nix
  (hello { }).override { capLints = "warn"; }
  ```

- Lint configuration mirroring Cargo.toml's `[lints]` table. Keys are
  tool names (`rust`, `clippy`, `rustdoc`); values map lint names to
  either a level string (`"allow"`, `"warn"`, `"deny"`, `"forbid"`) or
  `{ level = "..."; priority = <int>; }`. Lower priorities are emitted
  first so that more specific lints can override them. Setting a
  non-empty `lints` raises the default `capLints` to `"forbid"` so the
  lints actually apply:

  ```nix
  (hello { }).override {
    lints.rust = {
      unsafe_code = "forbid";
      unused = {
        level = "deny";
        priority = -1;
      };
    };
  }
  ```

- Whether to compile the crate with `clippy-driver` instead of `rustc`.
  Build scripts (`build.rs`) keep plain `rustc`. The default `capLints`
  of `"allow"` suppresses all lints including clippy's, so this is
  usually paired with `capLints` and lint flags via `extraRustcOpts`:

  ```nix
  (hello { }).override {
    useClippy = true;
    capLints = "warn";
    extraRustcOpts = [
      "-Dwarnings"
      "-Wclippy::all"
    ];
  }
  ```

  When using a Rust toolchain that bundles its own `clippy-driver`
  (rust-overlay, Fenix), pass it via `clippy` so the sysroot matches:

  ```nix
  (hello { }).override {
    rust = myToolchain;
    clippy = myToolchain;
    useClippy = true;
    capLints = "warn";
  }
  ```

- Phases, just like in any other derivation, can be specified using
  the following attributes: `preUnpack`, `postUnpack`, `prePatch`,
  `patches`, `postPatch`, `preConfigure` (in the case of a Rust crate,
  this is run before calling the "build" script), `postConfigure`
  (after the "build" script),`preBuild`, `postBuild`, `preInstall` and
  `postInstall`. As an example, here is how to create a new module
  before running the build script:

  ```nix
  (hello { }).override {
    preConfigure = ''
      echo "pub const PATH=\"${hi.out}\";" >> src/path.rs"
    '';
  }
  ```

## Related cairns

- [[nix-reference]]
