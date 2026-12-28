# Table kits on their own site: kits.reeldinner.com (28 Dec 2026)

## Why

GitHub Pages caps one published site at 1 GB, and paying doesn't raise it. reeldinner.com is about 530 MB, and table kit pictures are the part that grows: about 2.5 MB a kit, 128 MB for the 54 live kits, about 255 MB once the next 50 land. Josh chose (28 Dec) to give the kits their own GitHub Pages site at kits.reeldinner.com, which gets its own 1 GB.

## What moves, what stays

- **Moves:** the pictures, `assets/kits/<film>-<year>/`. They are over 99% of a kit's weight. They go to the repo `jlaw8787/reel-dinner-kits` at the same paths, so `assets/kits/jaws-1975/whole-kit.webp` is served at `https://kits.reeldinner.com/assets/kits/jaws-1975/whole-kit.webp`.
- **Stays here:** the kit files `kits/<key>.js` (about 17 KB each, 0.9 MB for all 54), the tick list, Save PDF, Print, the phone invite code, `data/kit-flavour.json` and the fonts. Keeping the kit files here means the code that draws the pages stays in one repo, loads from the same site as the page, and keeps its version stamps.
- The kits repo also holds `CNAME` (kits.reeldinner.com), `robots.txt` (keeps search engines out; nobody needs to find the pictures on their own), `.nojekyll`, and an `index.html` and `404.html` that send people to reeldinner.com.

## How the site loads them

- **One setting**, top of `app.js`: `var KIT_SITE="https://kits.reeldinner.com/";`. Set it to `""` to serve the pictures from reeldinner.com again (only works while the pictures are still in this repo, or after `kits-site.cjs pull`).
- `window.KIT_BASE` is `KIT_SITE`, except on a local test server (any address with a port number, like localhost:4199), which always uses its own `assets/kits/`. The iPhone and Android app have no port, so they use the kits site.
- Every kit file starts its picture folder at `window.KIT_BASE`: `A=(window.KIT_BASE||"")+"assets/kits/"+KEY+"/"`. Pictures keep their `?v=` stamp.
- **Fallback:** if a picture from the kits site fails, the page's picture error listener tries this site's own copy once (`data-kit-home`), then the usual grey frame or the kit's own stand-in. While main still carries the pictures, a kits site outage costs nothing.
- **Save PDF and Print:** html2canvas already runs with `useCORS:true`. GitHub Pages sends `Access-Control-Allow-Origin: *` on every file, so pictures from the other site draw into the PDF.
- **Phone invite:** its background is drawn onto a canvas that is then saved or shared. A picture from another site taints the canvas unless it is asked for with permission headers, so every kit's `new Image()` now sets `crossOrigin="anonymous"`. Without that, Share and Save on the invite would fail.
- **Offline worker (sw.js):** stamped pictures from kits.reeldinner.com take the same saved-copy-first path as our own stamped files. Beta's sw.js is empty and stays that way.
- **Fonts and textures:** kit fonts come from `assets/fonts` on this site through `rdFontHref`, not from the kits site, so nothing changes there. Paper and tape textures are baked into the pictures.

## Tools

- `node scripts/kits-site.cjs stamp`: points every kit file (and `scripts/kits/lib/kit-template.js`, which pack.py fills in) at KIT_BASE and adds the invite's permission headers. Safe to run again. Run it after merging in kit files made before this change.
- `node scripts/kits-site.cjs sync [folder]`: copies this repo's `assets/kits/` into the kits repo checkout (default `../reel-dinner-kits`, or `KITS_REPO`). New and changed pictures go in, pictures a kit dropped come out. Then commit and push in the kits repo.
- `node scripts/kits-site.cjs pull [folder]`: the other way, for building and local tests once the pictures have left this repo.
- `node scripts/kits-site.cjs check [folder]`: every kit file stamped, every kit's pictures in the kits repo and the same as here, and how full the kits site is (warns past 80%, fails past 1 GB).
- `scripts/build-data.cjs`: KIT_VER (the `?v=` stamps) still hashes each kit file and its pictures, the same numbers as before. It reads the pictures from this repo's `assets/kits/`, else from the kits repo checkout, else keeps the stamp saved in `data/kit-stamps.json` while the kit file is unchanged and prints a warning. So clone the kits repo next to this one before building kits.
- `tests/kits-site.test.cjs` (runs on every push): every kit file points at KIT_BASE, the invite asks with permission headers, each kit's photo lands on the kits site, and the worker route is there.
- The kit makers (`scripts/kits/lib/pack.py`, the `web.py` scripts) are unchanged: they still write into this repo's `assets/kits/`. The new step is `sync` after them.

## Josh's steps (once)

1. GitHub, repo **reel-dinner-kits**: Settings, General, Danger zone, Change visibility to **Public**. (It was made private. Pages on a private repo needs a paid GitHub plan, and the pictures are public on the site anyway.)
2. Settings, Pages: Source **Deploy from a branch**, branch **main**, folder **/ (root)**, Save.
3. Same page, Custom domain: **kits.reeldinner.com**, Save. Do this before the DNS record, so nobody else can claim the address.
4. VentraIP, DNS for reeldinner.com, add one record: type **CNAME**, host **kits**, value **jlaw8787.github.io** (no repo name, no https). Leave the TTL as it is.
5. Back on Settings, Pages, once the domain check passes: tick **Enforce HTTPS** (the certificate can take up to an hour or so).

## Order to go live

1. Josh's steps above.
2. Check from a browser that `https://kits.reeldinner.com/assets/kits/jaws-1975/whole-kit.webp` loads with `access-control-allow-origin: *`.
3. Wait for the next 50 kits ("Build the next 50 Reel Dinner table kits", wip/kits-batch6 onward) to finish and go live. Don't touch their branches, beta's kit files or main meanwhile.
4. Merge main into wip/kits-site. Run `kits-site.cjs stamp` (their new kit files), `sync` into the kits repo, commit and push there, `build-data`, all tests, `check-ripple`, `kits-site.cjs check`.
5. Beta test: copy app.js, sw.js stays empty on beta, kits/*.js, films.js and index.html to beta (noindex kept as line 5). Open a few kits as a phone: tick list pictures, Save PDF in colour and Low ink, the phone invite Save and Share. Watch the network panel: pictures from kits.reeldinner.com, nothing failing.
6. On Josh's **deploy**: fast-forward main to wip/kits-site, run Publish site, then the same checks on reeldinner.com. Pictures still sit in main at this point, so the fallback covers any slip.
7. After a few days with the kits site serving: `git rm -r assets/kits`, add `assets/kits/` to `.gitignore` (local builds still write there), build-data (stamps stay the same, from the kits repo checkout), deploy on Josh's word. reeldinner.com drops by the kit pictures' size.

From step 7 on, a new kit is: build it here as now, `kits-site.cjs sync`, push the kits repo (safe at any time: nothing shows until a kit file points at it), then the kit file and build-data here, beta, deploy.

## Switching back

Before step 7: set `KIT_SITE=""` in app.js, build-data, deploy. After step 7: also `kits-site.cjs pull`, commit `assets/kits/` again (and take it out of `.gitignore`).

## When the kits site fills up

The kits site has the same 1 GB cap. At about 2.5 MB a kit that is roughly 400 kits. `kits-site.cjs check` warns past 80%. The way on is a second repo (kits2.reeldinner.com) and a per-kit site in the kit file instead of the one KIT_BASE. Not built yet.

## App (iPhone and Android)

`scripts/build-app.cjs` copies `assets/`, so before step 7 an app build carries the pictures too; after step 7 it won't, and the app loads them from the kits site (no port, so KIT_BASE is the kits site). It doesn't copy `kits/` today either, so kits in the app need a look when the app build is picked up again.
