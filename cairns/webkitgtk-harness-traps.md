+++
name = "webkitgtk-harness-traps"
description = "Rendering a page in webkitgtk 4.1 from a nix-shell to test it: four traps. A plain mkShell gives webkit no TLS backend so every https request dies as 'Load failed'; gtk_window_move is a no-op on Wayland; a 2x canvas backing store halves every lineWidth; and fetch() of a local file under file:// is CORS-blocked."
type = "reference"
tags = ["webkitgtk", "nix-shell", "testing", "harness", "tauri", "wayland"]
related = []
status = "migrated"
verified = 2026-09-28
+++

Measured 2026-09-27/28 with webkitgtk 2.52.6 (ABI 4.1) and GTK 3.24.52 in a nix-shell off a pinned nixpkgs, driven by PyGObject. Every trap below was diagnosed from the raw error and the fix confirmed by a subsequent run. The TLS one was proven by a test page going from `Load failed` on all 10 attempts to 1,539 successful requests with the single `GIO_EXTRA_MODULES` line added.

## Why webkitgtk specifically

nixpkgs' own minimal Tauri app, `pkgs/by-name/ca/cargo-tauri/test-app.nix` at cargo-tauri 2.11.4, takes exactly one webview buildInput on Linux:

```nix
webkitgtk_4_1              # and in all-packages.nix:
webkitgtk_4_1 = webkitgtk_6_0.override { gtk4 = gtk3; };
```

So testing a page in webkitgtk 4.1 is testing it in Tauri's Linux engine.

## Trap 1: no TLS backend, and it looks like your page is broken

A plain `mkShell` does not wire up what `wrapGAppsHook` does. webkit gets its TLS backend from glib-networking as a GIO module, and without it every https request fails instantly with WebKit's generic `"Load failed"`. It is not an HTTP status and not a CORS error, just a thrown fetch.

The page then reports whatever its own error path says (for example a "no data returned" message), which points away from the real cause.

```nix
shellHook = ''
  export GIO_EXTRA_MODULES=${pkgs.glib-networking}/lib/gio/modules
  export SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt
'';
```

Check `GIO_EXTRA_MODULES` first when fetch throws in a webkit harness. An empty value is the tell.

## Trap 2: your offscreen window is not offscreen

`win.move(-4000, -4000)` does nothing under Wayland: GTK cannot position its own windows there. The harness window opens on the desktop, and a bare `WebKit2.WebView` has no devtools (F12 is unbound; `set_enable_developer_extras(True)` gives a right-click Inspect Element instead).

If a window must be hidden, do not rely on `move()`.

## Trap 3: the canvas backing store is 2x

Drawing at `cv.width = cv.clientWidth * 2` for sharpness means everything drawn into that context renders at half the size the code says. `lineWidth = 3` is 1.5 CSS pixels; `lineWidth = 1` grid rules are hairlines. The same goes for any `g.font`.

Do not generalise from the mechanism to a symptom without checking. Before blaming this for small canvas text, grep for canvas text drawing (`fillText|strokeText|\.font\s*=`): if nothing draws text on a canvas, the real cause is elsewhere, for example a hardcoded inline `font-size` on DOM elements.

## Trap 4: fetch() of a local file is CORS-blocked under file://

The error is `"Cross origin requests are only supported for HTTP"`. A dynamically-injected `<script src>` is not subject to that check, so a large local dataset can ship as a script that sets a global instead of as JSON. The restriction goes away under Tauri's custom scheme.

## What a minimal harness needs

- a nix-shell with `webkitgtk_4_1`, `gtk3`, `pygobject` and `glib-networking`, with the `GIO_EXTRA_MODULES` shellHook above;
- a script that loads URLs, probes the DOM, snapshots PNGs and exits non-zero on failure;
- optionally, a hook that taps `window.fetch` before page scripts run, so every request's outcome is logged whether or not the page swallows it.

`nix-shell` needed a 500+ second timeout for these.

## A PASS is not a pass

A render script can report PASS on a page whose own output is a header row and nothing else. Loose pass criteria (readyState complete, body has children, no window errors) miss it, and a page error caught by the page's own try/catch never reaches `window.onerror`. Read the row counts, and look at the PNG.

## Known noise

- WebKit's web process exits with `free(): corrupted unsorted chunks` on teardown after a snapshot. Repeatable. The PNG is written first, so results are good. Cause unknown.
- Parallel harness runs share the `file://` origin's localStorage, so one run's test can land on another's saved page state. Force state explicitly in each run.
