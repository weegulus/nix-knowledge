+++
name = "nix-builtin-fetchclosure"
description = "builtins.fetchClosure -- Fetch a store path closure from a binary cache, and return the store path as a string with context."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-fetchclosure"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.fetchClosure

`builtins.fetchClosure args` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | experimental, needs `fetch-closure` |
| nix 2.36.0 | experimental, needs `fetch-closure` |
| determinate 3.24.5-main.59ec5e4 | experimental, needs `fetch-closure` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | experimental, needs `fetch-closure` |
| nixdram 2.36.0-4 | experimental, needs `fetch-closure` |
| nixsuper 2.35.0pre-b327961 | experimental, needs `fetch-closure` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Fetch a store path [closure](https://nix.dev/manual/nix/latest/glossary.html#gloss-closure) from a binary cache, and return the store path as a string with context.

This function can be invoked in three ways that we will discuss in order of preference.

**Fetch a content-addressed store path**

Example:

```nix
builtins.fetchClosure {
  fromStore = "https://cache.nixos.org";
  fromPath = /nix/store/ldbhlwhh39wha58rm61bkiiwm6j7211j-git-2.33.1;
}
```

This is the simplest invocation, and it does not require the user of the expression to configure [`trusted-public-keys`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-trusted-public-keys) to ensure their authenticity.

If your store path is [input addressed](https://nix.dev/manual/nix/latest/glossary.html#gloss-input-addressed-store-object) instead of content addressed, consider the other two invocations.

**Fetch any store path and rewrite it to a fully content-addressed store path**

Example:

```nix
builtins.fetchClosure {
  fromStore = "https://cache.nixos.org";
  fromPath = /nix/store/nph9br6y2dmciy6q3dj3fwk2brdlr4gh-git-2.33.1;
  toPath = /nix/store/ldbhlwhh39wha58rm61bkiiwm6j7211j-git-2.33.1;
}
```

This example fetches `/nix/store/r2jd...` from the specified binary cache,
and rewrites it into the content-addressed store path
`/nix/store/ldbh...`.

Like the previous example, no extra configuration or privileges are required.

To find out the correct value for `toPath` given a `fromPath`,
use [`nix store make-content-addressed`](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-store-make-content-addressed.html):

```console
# nix store make-content-addressed --from https://cache.nixos.org /nix/store/nph9br6y2dmciy6q3dj3fwk2brdlr4gh-git-2.33.1
rewrote '/nix/store/nph9br6y2dmciy6q3dj3fwk2brdlr4gh-git-2.33.1' to '/nix/store/ldbhlwhh39wha58rm61bkiiwm6j7211j-git-2.33.1'
```

Alternatively, set `toPath = ""` and find the correct `toPath` in the error message.

**Fetch an input-addressed store path as is**

Example:

```nix
builtins.fetchClosure {
  fromStore = "https://cache.nixos.org";
  fromPath = /nix/store/nph9br6y2dmciy6q3dj3fwk2brdlr4gh-git-2.33.1;
  inputAddressed = true;
}
```

It is possible to fetch an [input-addressed store path](https://nix.dev/manual/nix/latest/glossary.html#gloss-input-addressed-store-object) and return it as is.
However, this is the least preferred way of invoking `fetchClosure`, because it requires that the input-addressed paths are trusted by the Nix configuration.

**`builtins.storePath`**

`fetchClosure` is similar to [`builtins.storePath`](#builtins-storePath) in that it allows you to use a previously built store path in a Nix expression.
However, `fetchClosure` is more reproducible because it specifies a binary cache from which the path can be fetched.
Also, using content-addressed store paths does not require users to configure [`trusted-public-keys`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-trusted-public-keys) to ensure their authenticity.
