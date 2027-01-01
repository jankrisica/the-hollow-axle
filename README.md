# The Hollow Axle

Prewar Bugatti, Type 35 onwards. Static site: Astro, Markdown, no database.

    npm install
    npm run dev            # local preview, drafts included
    npm run build          # production build into dist/, drafts left out
    npm run build:drafts   # build with drafts, for checking only

## Articles

Markdown files in `src/content/articles/`. New and unapproved articles carry `draft: true`.
To publish one, delete that line and push to `main`.

Every article needs `evidence` (`documented`, `probable`, `hearsay`) and `sources`.
The build stops if a published article has a source marked `incomplete: true`.

Links live in `src/data/links.yaml`. Every link must say what it is about.

## Publish our own words and drawings only

No scans, no photos without a licence, no Bugatti Trust drawings.
Keep source material in `sources-private/`, which git ignores.

Logo and figures are drawn by `scripts/make-graphics.py` (needs Python, fonttools, brotli).

## Hosting

Cloudflare Workers, static assets only, configured in `wrangler.jsonc`.
Connected to this repository: build command `npm run build`, deploy command `npx wrangler deploy`.
Every push to `main` goes live. `git revert` and push to undo.

## Photo licences

| File | Author | Licence |
|---|---|---|
| `src/assets/4959-*.jpg` | Crops of the same photograph as below | CC BY-SA 4.0 |
| `src/assets/4871-*.jpg` | Crops of the Agence Rol photograph of 17 May 1928 | Public domain, credit: gallica.bnf.fr / BnF |
| `src/assets/paint-layers.jpg`, `axle-silhouette.jpg` | Own drawings | – |
| `public/figures/4871-dijon-1928*.jpg` | Agence Rol, 1928, [original](https://gallica.bnf.fr/ark:/12148/btv1b53198784s). Cropped. | Public domain, credit: gallica.bnf.fr / BnF |
| `src/assets/type-35b-4959.jpg`, `public/og.jpg` | Deborah Del Coro / Tomás Del Coro, [original](https://commons.wikimedia.org/wiki/File:1930_Bugatti_Type_35B_Grand_Prix_(54584014345).jpg). Background replaced, colours slightly muted. | CC BY-SA 4.0, including our edited version |
