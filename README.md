# media

Placeholder (FPO) images, videos and SVGs for CodePen and HTML prototypes, served from GitHub Pages so every file has a stable public URL. Also a font and icon library, so any pen or prototype can use them without copying files in.

- **Gallery:** https://vanturk.github.io/media/ (click any file to copy its URL, an HTML tag, a CSS background or, for SVGs, the markup itself)
- **File list:** https://vanturk.github.io/media/manifest.json
- **Starter stylesheet:** https://vanturk.github.io/media/reset.css (its own token set, kept for older pens)
- **Generic design system tokens and fonts:** https://vanturk.github.io/media/tokens/generic.css
- **Starter page:** https://vanturk.github.io/media/starter.html (the gallery's Copy HTML button copies it)
- **Font list:** https://vanturk.github.io/media/fonts/fonts.json · **Icon list:** https://vanturk.github.io/media/icons/phosphor.json

## What's in here

```
media/
├── dessert/          cinema · landscape · portrait · square   (0–17.webp each)
├── fruit/            cinema · landscape · portrait · square   (0–17.webp each)
├── interior-design/  cinema · landscape · portrait · square   (0–13.webp each)
├── oversize/         cinema · landscape · portrait · square   (0–13.webp each)
├── male/             landscape · portrait · square            (0–10.webp each)
├── female/           landscape · portrait · square            (0–10.webp each)
├── baking/           cinema · landscape · portrait · square   (1–13.webp each)
├── bread/            cinema · landscape · portrait · square   (1–14.webp each)
├── buildings/        cinema · landscape · portrait · square   (1–17.webp each)
├── friends/          cinema · landscape · portrait · square   (1–8.webp each)
├── pasta/            cinema · landscape · portrait · square   (1–12.webp each)
├── veggies/          cinema · landscape · portrait · square   (1–28.webp each)
├── pokemon/          square                                   (1–24.webp)
├── vids/             landscape · portrait · square            (vid-1 … vid-10.mp4 each)
├── svg/              arrows/set-1 … set-5 (8 each) · shapes/ · vector/ · 2 loose files
│   ├── shapes/       abstract (37) · geometric (29) · line (11) · starburst (32)
│   └── vector/       fish (15) · flowers (12) · insects (24) · leaf (18)
├── fonts/            fonts.json: 100 fonts with their Fontshare or Google Fonts link (no font files)
├── icons/            phosphor.json: names, tags and categories of the 1,512 Phosphor icons (files come from jsDelivr)
├── tokens/           generic.css: the Generic design system's tokens as CSS variables, plus its two Fontshare fonts
├── starter.html      a new-experiment starter: tokens, type styles, icons, placeholder images, an about dialog
├── reset.css
└── manifest.json
```

| Shape | Images | Videos |
|---|---|---|
| cinema | 2000×960 (baking, bread, buildings, friends, pasta, veggies: 1200×576) | |
| landscape | 2000×1350 (male, female: 800×540; baking, bread, buildings, friends, pasta: 1200×800; veggies: 1200×900) | 960×540 |
| portrait | 800×1080 (baking, bread, buildings, friends: 800×1200; veggies: 900×1200) | 540×960 |
| square | 800×800 (baking, bread, buildings, friends, pasta, veggies: 1000×1000; pokemon: 475×475) | 720×720 |

- **Images:** WebP, quality 80. In the folders numbered from 0, `0.webp` is a grey placeholder graphic; baking, bread, buildings, friends, pasta and veggies start at `1.webp`. Pokémon images have transparent backgrounds. A few images are off their shape's usual size (cinema 2025×960 and 2000×959, three baking landscapes at 1200×801, one friends square at 1500×1500); `manifest.json` has the exact size of every file.
- **Smaller cinema crops:** the cinema images in baking, bread, buildings, friends, pasta and veggies are center crops of their landscape images, kept at 1200 wide rather than enlarged to 2000. They have the same proportions as the other cinema images.
- **SVGs:** 220 files, kept in their own folders rather than split into shapes, so each file is its native size (`manifest.json` lists them). Shapes and vectors are numbered `1.svg`, `2.svg` and so on, with no leading zeros. Arrows are named by direction, including the spellings `set-3/bototm-left.svg` and `set-5/bottom-rigth.svg`. Insects jump from `10.svg` to `21.svg`. Most are dark `#181818` line work on a transparent background. They've been run through SVGO (coordinates rounded to two decimal places; `viewBox`, sizes and IDs kept).
- **Videos:** MP4 (H.264), each about 1 MB or less, set to start playing before the whole file downloads. The same `vid-N` is the same clip in all three shapes. Clips 3, 6 and 8 have no sound; the rest do.
- **Total size:** about 90 MB.

## URLs

```
https://vanturk.github.io/media/<category>/<shape>/<n>.webp
https://vanturk.github.io/media/vids/<shape>/vid-<n>.mp4
https://vanturk.github.io/media/svg/<folder>/<name>.svg
```

**Image**

```html
<img src="https://vanturk.github.io/media/interior-design/landscape/3.webp"
     alt="" width="2000" height="1350" style="width:100%;height:auto">
```

**Background video** (browsers only autoplay muted video)

```html
<video autoplay muted loop playsinline
       src="https://vanturk.github.io/media/vids/portrait/vid-6.mp4"></video>
```

**SVG** (to restyle strokes and fills with CSS, use the gallery's "Inline SVG" copy option instead)

```html
<img src="https://vanturk.github.io/media/svg/shapes/starburst/1.svg"
     alt="" width="300" height="300">
```

**Starter stylesheet**

```html
<link rel="stylesheet" href="https://vanturk.github.io/media/reset.css">
```

**CSS background**

```css
.hero { background: url("https://vanturk.github.io/media/oversize/cinema/2.webp") center / cover; }
```

**A random image from the manifest**

```js
const m = await (await fetch("https://vanturk.github.io/media/manifest.json")).json();
const pick = list => list[Math.floor(Math.random() * list.length)];
const img = pick(m.images.fruit.square);
document.querySelector("img").src = m.base + img.src;
// SVGs are grouped by folder: m.svgs["svg/shapes/starburst"], m.svgs["svg/arrows/set-1"], …
```

All of these work as they are in CodePen, JSFiddle or a local HTML file.

## Fonts

No font files live here. `fonts/fonts.json` lists 99 Fontshare fonts and Mona Sans, each with a link that loads it from Fontshare's or Google's servers. The gallery's **Fonts** view copies the HTML link, a CSS `@import` or the `font-family` line:

```html
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=satoshi@1,2">
```
```css
font-family: "Satoshi", sans-serif;
```

- **License.** 64 are Fontshare's own fonts under the ITF Free Font License. It allows them on your own sites but forbids hosting the files in a public repository, which is why they aren't copied here. **Not for client work:** a client needs their own copy from fontshare.com. The other 36 are open-licensed (SIL OFL) and have no such limit. Each entry in `fonts.json` names its license.
- **Variable where possible.** A link asks for the variable font when the family has one, so every weight from one file.
- **No `&display=swap`.** It's Fontshare's default anyway, and some URLs with it return a stale copy that also loads an unrelated font.
- **Fira Sans** is left out on purpose (`SKIP` in the build script).
- **For projects you keep,** copy the font files into the project rather than relying on these links. Paid fonts (At Aero, Quark and the rest) are never listed here; they stay on kayhan.me under their own web licenses.

To pick up new or changed Fontshare fonts, rebuild the list (needs curl). The script tests every link and keeps one that loads only its own font:
```bash
python3 scripts/build-fonts.py
```

## Icons

[Phosphor](https://phosphoricons.com) 2.1.1 (MIT), all six weights. The files aren't copied here: jsDelivr already serves every version of the npm package, pinned, so `icons/phosphor.json` only holds the names, tags and categories the gallery searches. The **Icons** view copies inline SVG, the URL or an `<img>` tag.

```
https://cdn.jsdelivr.net/npm/@phosphor-icons/core@2.1.1/assets/<weight>/<name>.svg          (regular)
https://cdn.jsdelivr.net/npm/@phosphor-icons/core@2.1.1/assets/<weight>/<name>-<weight>.svg (thin, light, bold, fill, duotone)
```

Inline SVG uses `fill="currentColor"`, so it takes the text colour around it.

## Design system tokens and the starter

`tokens/generic.css` is the Generic design system (a private Claude artifact) as one CSS file: 233 colours, the font sizes, spacing, radius and layout values, `--font-display` (Cabinet Grotesk), `--font-sans` (Satoshi) and `--font-mono`, with `@import`s that load the two typefaces from Fontshare. Link it and every token is a variable:

```html
<link rel="stylesheet" href="https://vanturk.github.io/media/tokens/generic.css">
```

It's generated, so change the design system, download its `project/tokens.json`, then:
```bash
python3 scripts/build-tokens.py <path to tokens.json> tokens/generic.css
```

`starter.html` is a new-experiment page built on it: a sticky bar with the story behind an info icon, a headline, lead and button, a 1/2/3-column card grid with placeholder images, and Phosphor icons inlined. Copy it from the gallery, paste, and start replacing.

## Adding or changing files

1. Settle file sizes **before** committing. Git keeps every version of every file, so replacing a file later still leaves the old copy in the repo's size.
2. Image folders follow `<category>/<shape>/<n>.webp`, with shape one of `cinema`, `landscape`, `portrait` or `square`. A new category folder shows up in the gallery automatically once the manifest is rebuilt.
3. Keep videos at 960×540 (landscape), 540×960 (portrait) or 720×720 (square), about 1 MB or less, and in the same `vid-N` numbering across all three shapes. To encode one (swap the `scale` for the shape):
   ```bash
   ffmpeg -i in.mp4 -vf scale=960:540:flags=lanczos -c:v libx264 -preset veryslow -profile:v high -pix_fmt yuv420p -crf 27 -c:a copy -movflags +faststart out.mp4
   ```
4. SVGs go anywhere under `svg/`, with any folder depth or file name (number them without leading zeros). Optimize them before committing:
   ```bash
   npx svgo@4 --config scripts/svgo.config.mjs -rf svg
   ```
5. Rebuild the file list (needs `ffprobe`, from `brew install ffmpeg`):
   ```bash
   bash scripts/build-manifest.sh
   ```
6. Commit and push. Pages updates within a minute or two.

Use plain Git, not Git LFS. GitHub Pages doesn't serve LFS files.

## Search engines

The gallery page carries a `noindex` tag. Images and videos are blocked from crawlers by https://vanturk.github.io/robots.txt, which lives in the separate [`vanturk.github.io`](https://github.com/vanturk/vanturk.github.io) repo. This keeps the files out of search results but doesn't make them private: anyone with a URL can open them, and this repo is public.

## Limits

| | Limit |
|---|---|
| Single file | Blocked over 100 MiB; warning over 50 MiB |
| Published Pages site | 1 GB maximum |
| Pages bandwidth | 100 GB/month (soft limit) |

Checked October 2026. See [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits).

## What not to use

- **raw.githubusercontent.com links.** They aren't a CDN, can be rate-limited, and some file types come back with the wrong content type.
- **jsDelivr for the videos or images.** It is fine for npm packages like Phosphor, but its [terms](https://raw.githubusercontent.com/jsdelivr/jsdelivr/master/Terms%20of%20Use.md) rule out general media hosting.
