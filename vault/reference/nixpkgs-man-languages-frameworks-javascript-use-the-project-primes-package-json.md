---
source: cairns/nixpkgs-man-languages-frameworks-javascript-use-the-project-primes-package-json.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-javascript-use-the-project-primes-package-json

> nixpkgs manual, languages-frameworks/javascript.section.md: Use the project's `package.json` -- Exceptions to this rule are: - Sometimes the project assumes some dependencies are installed globally.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/javascript.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#javascript-upstream-package-json

### Use the project's `package.json` {#javascript-upstream-package-json}

Exceptions to this rule are:

- Sometimes the project assumes some dependencies are installed globally. Add them to the `package.json` manually (`yarn add xxx` or `npm install xxx`). Run locally installed CLI tools with `npx`, for example `npx postcss`. That is how you call them in the phases.
- Sometimes there is a version conflict between some dependency requirements. In that case you can fix a version by removing the `^`.
- Sometimes a script in `package.json` does not work as is. It might call a CLI tool that is not available, or `cd` into a directory with a different `package.json`, which is common with workspaces. Read what the script does. Reproduce it in the build phases. For example, a `build` script may call `build:ui` and `build:server` in turn. If one fails, split them into separate steps.

  ```sh
  yarn build:ui
  yarn build:server
  # OR
  npm run build:ui
  npm run build:server
  ```

  When you need to override `package.json`, it is best to use the one from the project and make explicit overrides. Here is an example:

  ```nix
  {
    patchedPackageJSON = final.runCommand "package.json" { } ''
      ${lib.getExe jq} '.version = "0.4.0" |
        .devDependencies."@jsdoc/cli" = "^0.2.5"
        ${sonar-src}/package.json > $out
    '';
  }
  ```

  You still need to commit the modified version of the lock files, but at least the overrides are explicit for everyone to see.

## Related cairns

- [[nix-reference]]
