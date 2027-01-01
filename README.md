# The Hollow Axle

Prewar Bugatti, Type 35 onwards. Static site: Astro, Markdown, no database.

    npm install
    npm run dev            # local preview, drafts included
    npm run build          # production build into dist/, drafts left out
    npm run build:drafts   # build with drafts, for checking only

## Articles

Unrestored cars: one file per chassis in `src/content/cars/`, named after the number (`4871.md` becomes `/cars/4871/`). `story` is the id of the article about the car.

Markdown files in `src/content/articles/`. New and unapproved articles carry `draft: true`.
To publish one, delete that line and push to `main`.

Articles in the Workshop section are set on drawing paper (`src/styles/workshop.css`). To open one with a drawing, save it as `src/drawings/<article id>.svg`.

Every article needs `evidence` (`documented`, `probable`, `hearsay`) and `sources`.
The build stops if a published article has a source marked `incomplete: true`.

Race pages are single files in `src/pages/races/`, each with its own poster colours in `src/styles/races.css`. They have no draft flag: once pushed, they are live. Add a new one to the list in `src/pages/races/index.astro`.

Links live in `src/data/links.yaml`. Every link must say what it is about.

Films: paste the embed code from YouTube (Share, Embed) inside `<figure class="wide film">…<figcaption>…</figcaption></figure>`. Use the address `www.youtube-nocookie.com` (the privacy-enhanced mode in the YouTube form), add `loading="lazy"` and leave out the `?si=…` part, which is only a share tag. On a car page list the films under `films:` in the file of the car instead.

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
| `src/drawings/the-hollow-axle.svg` | Own drawing of the steps described in the Bugatti revue, not to scale | Own |
| `src/assets/mulhouse-*.jpg`, `public/figures/mulhouse-*.jpg` | Jan's own photographs, Musée National de l'Automobile, Mulhouse | Own. The museum allows private use; ask before any commercial use |
| `src/assets/ntm-*.jpg`, `public/figures/ntm-*.jpg` | Jan's own photographs, National Technical Museum, Prague, exhibition Vavříny s vůní benzínu, 2021–22 | Own |
| `public/figures/madonie-1928.svg` | Own drawing. Road from OpenStreetMap (OSRM, January 2027), coast from Natural Earth, lettering Josefin Slab (OFL) | Road data ODbL, credit: © OpenStreetMap contributors |
| `public/figures/madonie-1928-poster.svg` | The same drawing in the colours of the Targa Florio page | As above |
| `src/assets/races/targa-caltavuturo.jpg` | Davide Mauro, [original](https://commons.wikimedia.org/wiki/File:Panorama_di_Caltavuturo.jpg). Cropped slightly, reduced. | CC BY-SA 4.0 |
| `src/assets/races/targa-madonie.jpg` | Biggs, [original](https://www.flickr.com/photos/ee_biggs/26480846869/) | CC BY 2.0 |
| `src/assets/races/targa-gangi.jpg` | Michele Ursino, [original](https://www.flickr.com/photos/micurs/6230500609/). Cropped. | CC BY-SA 2.0 |
| `src/assets/races/targa-hillside.jpg` | Carlo Columba, [original](https://www.flickr.com/photos/lorca/1356084015/) | CC BY-SA 2.0 |
| `src/assets/races/targa-junek-1928.jpg` | Le Sport Universel Illustré, 1928, [original](https://commons.wikimedia.org/wiki/File:Eliska_Junkova,_cinqu%C3%A8me_de_la_Targa_Florio_1928.jpg) | Public domain |
| `src/assets/races/targa-time-sheet.jpg`, `targa-cups.jpg`, `targa-column.jpg` | Own photographs. No name on the page. | Own |
| `src/assets/races/monaco-finish.jpg` | Agence Meurisse, 1929, [original](https://commons.wikimedia.org/wiki/File:William_Grover-Williams_at_the_1929_Monaco_Grand_Prix.jpg). Cropped and retouched copy. | Public domain, credit: gallica.bnf.fr / BnF |
| `src/assets/races/monaco-number-12.jpg` | Press photograph, 1929, photographer not found. | Unknown, take down on request |
| `src/assets/races/pending/` | Photos with no known source. Not in git, never published. | Unknown |
| Track outline in `src/pages/races/monaco-1929.astro` | Own drawing based on [f1-circuits](https://github.com/bacinger/f1-circuits) by Tomislav Bacinger | See that repository |
| `public/og-targa-florio-1928.jpg`, `og-monaco-1929.jpg` | Own drawings, made from the two race pages | Own |
| `public/figures/4871-dijon-1928*.jpg` | Agence Rol, 1928, [original](https://gallica.bnf.fr/ark:/12148/btv1b53198784s). Cropped. | Public domain, credit: gallica.bnf.fr / BnF |
| `src/assets/type-35b-4959.jpg`, `public/og.jpg` | Deborah Del Coro / Tomás Del Coro, [original](https://commons.wikimedia.org/wiki/File:1930_Bugatti_Type_35B_Grand_Prix_(54584014345).jpg). Background replaced, colours slightly muted. | CC BY-SA 4.0, including our edited version |

## How the articles should sound

One person who likes these cars, telling a friend about them. He knows a lot, admits what he does not know, and is amused rather than impressed.

- Write "I", not "we". Full paragraphs, sentences of different lengths, few subheadings.
- Start with a scene, a person or an oddity, not with a definition.
- Dry humour comes out of the facts. Never invent a fact, a feeling or an experience for the sake of a joke.
- Do not end every paragraph on a punchline, and do not give every article the same skeleton. What is unknown belongs in the story.
- How certain a claim is must survive the rewriting: "is said to", "seems to" and "according to" stay.
