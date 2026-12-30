# DESIGN.md — Pixel-Art GitHub Profile Architecture

> **Target Repository:** `shriyashthechamp-hash/shriyashthechamp-hash`
> **Profile Owner:** Shriyash Deshmukh (`@shriyashthechamp-hash`) — Product-Focused Full-Stack & AI/ML Engineer · B.Tech CS (AI/ML), Newton School of Technology, Pune (Class of 2029)
> **Primary References:** `ref.png` (Pixel-Art Developer Workspace Hero) & `ref2.png` (Pixel-Art GitHub Dashboard)
> **Status:** Blueprint / Specification Only — awaiting review before implementation.

---

## Epistemic Convention Used Throughout This Document

To maintain strict engineering honesty, every claim in this specification is categorized into one of three buckets:

- **[Observed]:** Directly visible or pixel-sampled from `ref.png` (`1726 × 1106`) and `ref2.png` (`1698 × 1396`), or verified via live GitHub API audit of `shriyashthechamp-hash`.
- **[Inferred]:** Architectural or visual design deductions derived from the references' layout geometry, color relationships, and pixel-grid behavior.
- **[Proposed]:** Original independent implementation decisions designed to reproduce and elevate the experience without relying on any paid third-party template.

---

## 1. Executive Design Direction

**[Proposed]** Recreate the tactile, cozy, retro-terminal engineering world shown in `ref.png` and `ref2.png` as a **100% self-owned, automated, zero-paid-dependency GitHub Profile system** tailored to Shriyash Deshmukh's real repositories, commits, and AI/ML + Full-Stack engineering identity.

The experience unites two tightly coupled visual registers:
1. **A Living Pixel-Art Workspace Hero** (`ref.png` lineage): A warm, dark-navy pixel-art room where the central monitor continuously scrolls **real recent Git commits** from Shriyash's public repositories (generated as an optimized pixel-art GIF via Python + Pillow in GitHub Actions), and the right-hand bookshelf dynamically encodes his actual primary programming languages as color-coded books.
2. **A Retro-Terminal Engineering Dashboard** (`ref2.png` lineage): Dark `#161B22` rounded cards framed with `#272C35` hairline borders, crisp `#64B75D` terminal-green section prompts (`> ABOUT`, `> PROJECTS`, `> TECH STACK`, `> ACTIVITY`, `> OPEN SOURCE`, `> ACHIEVEMENTS`, `> CONNECT`) with dashed horizontal rules, large bitmap statistics, and a 2-column project grid with distinctive pixel-art thumbnails.

A recurring, custom-designed **Pixelated `Y` Motif** (inspired by the distinctive `Y` glyph in `SHRIYASHTHECHAMP` in `ref.png`) serves as Shriyash's subtle personal signature across section accents, workspace details, and the closing footer.

---

## 2. Detailed Screenshot Analysis

### 2.1 Reference 01 — Pixel-Art Hero Workspace (`ref.png`)

#### Directly Observed (`1726 × 1106` viewport capture)
- **Hero Frame:** Rounded-rectangle horizontal illustration embedded inside GitHub's dark `#0E1117` / `#111518` README surface, with an approximate inner illustration aspect ratio of **~1.94:1** (e.g., `960 × 495` or `1200 × 620`).
- **Room Backdrop:** Deep navy interior wall with subtle alternating vertical wallpaper stripes (`#1F2334` and `#1D2130`) and a warm dark-brown horizontal plank floor (`#3B2C24` with darker plank seams).
- **Name Placard (Top Center):** Cream-colored rectangular banner (`#ECE9E1`) with a thick dark pixel outline (`#111518`), displaying `SHRIYASHTHECHAMP` in custom monospaced pixel-art block capitals.
- **Left Wall — Window:** Four-pane pixel window with dark muntin bars (`#111518`), bright sky blue panes (`#7CC4FF`), a pixelated yellow sun (`#FFD84F`) partially overlapped by a white pixel cloud (`#FFFFFF`), and a warm brown wooden sill (`#6B4B31`).
- **Left Floor — Potted Plant:** Terracotta square pixel pot (`#9A5B3A`) with a green stem and alternating blocky pixel leaves (`#2BA143`).
- **Center — Desk, Lamp, Chair, Mug & Monitor:**
  - Wide warm-brown desk (`#6B4B31`) with darker underside shading (`#583924`) and two legs.
  - Desk lamp on the left side of the desk with a warm yellow shade (`#F1CC60`) casting a subtle translucent triangular light cone downward.
  - Central widescreen monitor with a dark slate pixel bezel (`#3B4151`) and deep midnight-blue terminal screen (`#0E1C37`).
  - Inside the monitor: `$ git log --oneline` header followed by 6 visible lines of real commit history (`HAQ_CONST`, `NAMMA_SPACE`, `VYRA`) rendered in crisp mint/terminal green (`#87C7AB`), slightly clipped at the right margin like a real terminal viewport.
  - Minimalist dark-gray T-shaped pixel desk chair (`#3B4151`) overlapping the front of the desk.
  - Cream pixel coffee mug (`#ECE9E1`) resting on the desk to the right of the monitor.
- **Right Wall — Clock & Dynamic Bookshelf:**
  - Circular wall clock with cream face (`#F2E7D9`), thick dark rim (`#111518`), and dark hands positioned around ~10:10.
  - Two floating warm-brown wall shelves (`#6B4B31`). The upper shelf holds 5 upright pixel books of varying widths and heights in distinct colors: Blue (`#3870AF`), Teal/Steel Blue, Yellow (`#F1CC60`), Purple (`#663399`), and Red-Orange (`#E14C26`).
- **Right Floor — Pixel Cat:** Sleeping ginger/orange pixel cat (`#E7A65C`) resting beneath the lower shelf, with a faint floating pixel `Z` (`#3B4151`) drifting above it.
- **Caption Below Illustration:** One-line muted narrative caption: *"The monitor scrolls my latest commits; the shelf holds a book for each language I write."* followed by a link (`GitHub`).

#### Inferred Design Decisions
- The entire illustration is authored on a **coarse integer pixel grid** (roughly `4px` or `5px` logical pixel blocks at 1× display scale) so edges stay razor-sharp without anti-aliasing blur.
- The bookshelf book widths and colors are **data-driven**: each book represents a programming language from the user's GitHub repositories, with width proportional to usage and color mapped to GitHub Linguist colors.
- The monitor is the **sole high-motion focal point**; environmental details (cat `Z`, subtle glow, clock) are kept static or ultra-subtle so the viewer's eye locks immediately onto the live commit feed.

---

### 2.2 Reference 02 — Pixel-Art GitHub Dashboard (`ref2.png`)

#### Directly Observed (`1698 × 1396` viewport capture)
- **A. About Panel:**
  - Full-width dark card (`#161B22`) with rounded corners (`~12px`) and a subtle 1px border (`#272C35`).
  - Top-left kicker: `> ABOUT` in pixel font, terminal green (`#64B75D`).
  - Primary title: `shriyashthechamp-hash` in crisp bold white sans-serif (`#FFFFFF`).
  - One-line bio in light gray (`#C9D1D9` / `#D0D7DE`).
  - Bottom metadata line in muted monospace/gray (`#9298A0`): `2 followers · 44 repositories · ★ 0 stars`.
  - Right-aligned square pixel-art avatar inside a double-framed white/dark border (`#FFFFFF` outer stroke, `#F1F6FB` inner tile).
- **B. Statistics Strip:**
  - Full-width horizontal dark card (`#161B22`, border `#272C35`, `~12px` radius) directly below the About panel.
  - Four evenly distributed columns, left-aligned within each column:
    1. `205` / `COMMITS`
    2. `12` / `PULL REQS`
    3. `0` / `STARS`
    4. `9D` / `BEST STREAK`
  - Large numerals rendered in crisp white bitmap/pixel typography (`#FFFFFF`); uppercase labels beneath rendered in smaller muted pixel typography (`#9298A0`).
- **C. Section Heading System:**
  - `> PROJECTS` in pixel green (`#64B75D`), aligned flush-left, immediately followed by a horizontal dashed line (`#272C35`) spanning the remaining width of the container.
- **D. Project Cards (2-Column Grid):**
  - Symmetrical 2-column × N-row grid with consistent horizontal and vertical gutters (`~16px`).
  - Each card (`#161B22`, border `#272C35`, `~12px` radius) contains:
    - **Left:** Square rounded pixel-art thumbnail (`~92 × 92` px, `~8px` radius) featuring a symmetrical 8×8 / 10×10 pixel-art glyph/identicon tinted by the repository's primary language (navy `#1E3556` + steel blue `#4571A1` for Python/TypeScript; olive `#6B6532` + bright yellow `#EEE170` for JavaScript).
    - **Right Top:** Bold white repository name (`#FFFFFF`) and concise muted description (`#9298A0`).
    - **Right Bottom:** Left-aligned green pixel star + count (`★ 0` in `#64B75D`), right-aligned small language icon + language name (`Python`, `TypeScript`, `JavaScript`) in `#9298A0`.

#### Inferred Design Decisions
- Every dashboard block in `ref2.png` is rendered as a **self-contained SVG or PNG card** (not raw Markdown tables), which is the only way GitHub READMEs can display custom pixel fonts, exact border radii, dashed horizontal section rules, and tight multi-column internal alignment without GitHub's Markdown sanitizer stripping styles.
- Keeping all dashboard cards on `#161B22` over GitHub's `#0D1117` / `#0E1117` dark canvas creates a native, seamless "embedded OS" feel rather than clashing rectangular stickers.

---

## 3. Visual Element Inventory

| # | Element | Reference | Static vs. Animated | Data-Driven? |
| :- | :--- | :--- | :--- | :--- |
| 1 | Pixel-art developer room backdrop (wall, floor, window, desk, plant, mug, chair) | `ref.png` | Static base layer | No |
| 2 | Hanging pixel name placard (`SHRIYASH DESHMUKH`) | `ref.png` | Static (custom bitmap lettering) | No |
| 3 | Central monitor terminal (`$ git log --oneline`) | `ref.png` | **Animated (scrolling GIF)** | **Yes (GitHub API)** |
| 4 | Dynamic language bookshelf (colored pixel books) | `ref.png` | Static per build (regenerated) | **Yes (GitHub API)** |
| 5 | Wall clock & sleeping pixel cat (`Z`) | `ref.png` | Subtle loop (optional GIF frames) | No |
| 6 | Section headers (`> ABOUT`, `> PROJECTS`, etc. + dashed rule) | `ref2.png` | Static SVG (optional blinking `>`) | No |
| 7 | About Me panel + pixel-art avatar frame | `ref2.png` | Static SVG (regenerated) | **Yes (GitHub API)** |
| 8 | 4-metric Statistics Strip (Commits, PRs, Stars, Best Streak) | `ref2.png` | Static SVG (regenerated) | **Yes (GitHub GraphQL)** |
| 9 | 2-column Featured Project Cards with custom pixel thumbnails | `ref2.png` | Static SVG/PNG (regenerated) | **Yes (GitHub API)** |
| 10 | Pixelated `Y` Identity Motif | `ref.png` / Custom | Static SVG + subtle animated variant | No |
| 11 | Contribution Snake & Activity Dashboard | Extension | **Animated SVG** (`Platane/snk`) | **Yes (GitHub Actions)** |

---

## 4. Colour Palette (Measured HEX Values)

All primary HEX values below were sampled directly from `ref.png` and `ref2.png`.

### 4.1 Hero Illustration Palette (`ref.png` — Observed)

| Role | HEX | Usage |
| :--- | :--- | :--- |
| **Interior Wall (Base)** | `#1F2334` | Primary vertical wallpaper stripe |
| **Interior Wall (Alt Stripe)** | `#1D2130` | Alternating subtle wall stripe |
| **Outline / Deep Ink** | `#111518` | Window muntins, placard frame, clock rim |
| **Floor Wood (Dark)** | `#3B2C24` | Horizontal wood floor planks |
| **Furniture Wood (Mid)** | `#6B4B31` | Desk surface, window sill, floating shelves |
| **Furniture Wood (Shadow)** | `#583924` | Desk underside, shelf shadow, legs |
| **Monitor Bezel & Chair** | `#3B4151` | Monitor housing, desk chair, cat `Z` |
| **Terminal Screen Fill** | `#0E1C37` | Monitor CRT/LCD inner viewport |
| **Terminal Commit Text** | `#87C7AB` | Scrolling `$ git log --oneline` lines |
| **Placard & Mug Cream** | `#ECE9E1` | Name banner background, coffee mug |
| **Clock Face Cream** | `#F2E7D9` | Wall clock dial |
| **Window Sky Blue** | `#7CC4FF` | Four-pane daytime sky |
| **Sun / Lamp Highlight** | `#FFD84F` | Pixel sun in window |
| **Lamp Shade / JS Book** | `#F1CC60` | Warm yellow lamp shade & JavaScript book |
| **Plant Foliage Green** | `#2BA143` | Potted plant pixel leaves |
| **Plant Pot Terracotta** | `#9A5B3A` | Terracotta pot |
| **Pixel Cat Ginger** | `#E7A65C` | Sleeping cat body & tail |
| **Book Spine — Python/TS** | `#3870AF` | Blue book spine |
| **Book Spine — CSS/Other** | `#663399` | Purple book spine |
| **Book Spine — HTML** | `#E14C26` | Red-orange book spine |

### 4.2 Dashboard UI Palette (`ref2.png` — Observed & Extended)

| Role | Dark Mode HEX *(Observed)* | Light Mode HEX *(Proposed)* | Usage |
| :--- | :--- | :--- | :--- |
| **Outer Page Canvas** | `#0E1117` | `#FFFFFF` | GitHub native README backdrop |
| **Panel / Card Surface** | `#161B22` | `#F6F8FA` | About card, Stats strip, Project cards |
| **Card Border / Dashed Rule** | `#272C35` | `#D0D7DE` | 1px rounded borders & heading dividers |
| **Primary Terminal Green** | `#64B75D` | `#1A7F37` | `> ABOUT`, `> PROJECTS`, star counts, accents |
| **Primary Text** | `#FFFFFF` | `#1F2328` | Username, repo titles, large stat numerals |
| **Secondary Body Text** | `#D0D7DE` | `#24292F` | Bio sentence, project descriptions |
| **Muted Metadata** | `#9298A0` | `#57606A` | Followers/repos line, stat labels, language text |
| **Thumb Navy (TS/Python)** | `#1E3556` / `#4571A1` | `#DBEAFE` / `#1D4ED8` | Pixel thumbnail backdrop / foreground |
| **Thumb Gold (JavaScript)** | `#6B6532` / `#EEE170` | `#FEF3C7` / `#B45309` | Pixel thumbnail backdrop / foreground |
| **Thumb Violet (AI/Audio)** | `#2D1F4B` / `#A78BFA` | `#EDE9FE` / `#6D28D9` | *(Proposed)* AI/ML & VYRA accent |
| **Thumb Teal (Vision/Civic)** | `#13353A` / `#2DD4BF` | `#CCFBF1` / `#0F766E` | *(Proposed)* DRISHTI / HAQ accent |

---

## 5. Typography Recommendations

**[Critical GitHub Constraint]:** GitHub's `camo.githubusercontent.com` image proxy blocks external `@import` / `@font-face` network requests inside SVGs. Therefore, custom pixel fonts **must never rely on remote webfont URLs inside `<svg>`**. Instead, we use two deterministic rendering strategies:

1. **Bitmap-Baked / Path-Converted Pixel Text (for SVGs):** Render pixel headings (`> ABOUT`, `> PROJECTS`), large stat numerals (`205`, `12`, `0`, `9D`), and the hero placard directly via **Pillow (PNG/GIF)** or **SVG `<path>` / pixel-rect matrices** bundled with local `.ttf` fonts during the GitHub Actions build step (`fontTools` / Pillow `ImageFont.truetype`).
2. **System UI / Monospace Fallback (for crisp body copy in SVGs):** Use `-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif` for readable descriptions and `ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace` for secondary metadata.

### Recommended Open-Source Fonts (All SIL OFL 1.1 — Free & Commercial-Safe)

| Role | Primary Font | Alternative | Rendering Method |
| :--- | :--- | :--- | :--- |
| **Hero Placard (`SHRIYASH DESHMUKH`)** | **Press Start 2P** or custom 5×7 pixel-rect bitmap | **Silkscreen** | Baked into Hero PNG/GIF via Pillow |
| **Section Headings (`> ABOUT`, `> PROJECTS`)** | **Silkscreen** (Bold / Regular) | **Press Start 2P** | Path-baked SVG or 5×7 pixel-rect SVG |
| **Statistics Numerals (`205`, `12`, `9D`)** | **Silkscreen** / **VT323** | **Press Start 2P** | Path-baked SVG (`fontTools` or Pillow) |
| **Monitor Terminal (`$ git log --oneline`)** | **JetBrains Mono** / **Px437 IBM VGA8** | **DejaVu Sans Mono** | Crisp non-antialiased bitmap via Pillow |
| **Repo Titles & Body Descriptions** | System Sans (`Inter` / `-apple-system`) | `Segoe UI` | Native SVG `<text>` (sharp at any DPI) |

---

## 6. Pixel-Art Design Principles

To ensure every pixel-art asset feels drawn by the same hand rather than stitched from mismatched clipart:

1. **Unified Logical Pixel Grid (`4px` Macro-Pixel):** Author the Hero illustration on a logical grid of **`240 × 124` macro-pixels**, then upscale exactly **4× using Nearest-Neighbor (`Image.NEAREST`)** to **`960 × 496` px** (or 5× to `1200 × 620` px). Never mix fractional pixel sizes or bilinear blurring.
2. **Strict Anti-Aliasing Prohibition on Pixel Layers:** All pixel-art sprites, borders, book spines, and monitor text use hard pixel edges (`shape-rendering="crispEdges"` in SVG, `NEAREST` resampling in Pillow).
3. **2-Tone & 3-Tone Flat Color Blocking:** Follow `ref.png`'s shading discipline — no muddy soft gradients inside pixel objects. Depth comes from clean 1-macro-pixel highlight edges and darker underside planes (e.g., desk top `#6B4B31` + desk shadow `#583924`).
4. **Consistent Thumbnail Matrix (`12 × 12` Logical Pixels):** Every project card thumbnail uses a `12 × 12` logical pixel icon (upscaled 8× to `96 × 96` px) with a `1px` logical inner margin and rounded outer clip (`8px` radius), matching `ref2.png`'s visual weight.
5. **Restrained Lighting:** Soft translucency is permitted **only** for atmospheric light (the desk lamp's subtle yellow cone and a faint monitor screen glow), never on solid pixel geometry.

---

## 7. Hero Illustration Specification

- **Canvas Dimensions:** `960 × 496` px (`240 × 124` logical pixels @ 4× scale), rounded outer corners (`14px` radius) clipped cleanly over transparent or `#0E1117` backdrop.
- **Spatial Zones (Left → Right):**
  - **Left Zone (`x: 0..270`):** Four-pane sky window (`#7CC4FF`) with pixel sun/cloud, wooden sill, and floor potted plant (`#2BA143` / `#9A5B3A`).
  - **Center Zone (`x: 270..690`):**
    - Top hanging placard (`SHRIYASH DESHMUKH` or `SHRIYASH · AI/FS`) in cream `#ECE9E1` with dark border and custom pixelated `Y`.
    - Desk lamp (`#F1CC60`) to the left of the monitor.
    - Central monitor (`width: 280px, height: 185px`, bezel `#3B4151`, viewport `#0E1C37`) displaying the animated terminal commit scroll.
    - Desk (`#6B4B31`), chair (`#3B4151`), and cream mug (`#ECE9E1`) with a tiny pixel `Y` emblem stamped on the mug.
  - **Right Zone (`x: 690..960`):**
    - Wall clock (`#F2E7D9`) near top-right.
    - Two floating wooden shelves: top shelf holds **data-driven language books** generated dynamically from Shriyash's GitHub language bytes (TypeScript `#3178C6`, Python `#3572A5`, JavaScript `#F1E05A`, CSS `#663399`, HTML `#E34C26`).
    - Sleeping ginger pixel cat (`#E7A65C`) on the floor under the lower shelf with a gently alternating `z` / `Z` pixel animation.
- **Caption Line Below Hero (Markdown):**
  > *The monitor scrolls my latest public commits; the bookshelf holds a book for each language I write.*

---

## 8. Monitor Animation Specification

**[Proposed Architecture — Fully Automated & Real-Data Driven]**

Instead of faking commits or relying on a paid external renderer, a Python script (`scripts/generate_hero.py`) running in GitHub Actions composites the live commit terminal directly inside the pixel-art room and exports a single optimized **animated GIF** (`assets/generated/hero-workspace.gif`):

```mermaid
flowchart LR
    A[GitHub Actions Cron / Push] --> B[scripts/fetch_github_data.py]
    B -->|REST Events + GraphQL| C[data/profile_snapshot.json]
    C --> D[scripts/generate_hero.py]
    D -->|Base Room + Dynamic Bookshelf| E[Composite 48-64 Frames]
    E -->|Scroll Commit Buffer 2px/frame| F[Pillow Palette Quantize + Optimize]
    F --> G[assets/generated/hero-workspace.gif]
```

### Frame & Scroll Specification
1. **Commit Retrieval:** Fetch the latest 12–15 public commits across `shriyashthechamp-hash`'s repositories via `GET /users/shriyashthechamp-hash/events/public` (filtering `PushEvent`) supplemented by `GET /repos/{owner}/{repo}/commits?per_page=3` for recently updated repos (since GitHub Events API only retains 90 days / 300 events).
2. **Line Normalization:** Format each commit as `{REPO_SHORT}: {commit_message_first_line}` truncated cleanly to 34 characters so it fits inside the monitor viewport (`264 × 162` px) without ugly wrapping.
3. **Header Line (Pinned):** `$ git log --oneline` pinned at the top of the monitor viewport in `#FFFFFF` / `#ECE9E1`, with a blinking block cursor (`#64B75D`) on the prompt line.
4. **Scrolling Loop:**
   - Render 10–12 commit lines into a tall virtual terminal buffer (`264 × 240` px) in `#87C7AB` with 18px line height.
   - Advance the scroll offset smoothly by `3px` per frame across **~60 frames** at **120 ms/frame (~8.3 FPS)** so the loop repeats seamlessly back to line 1 (`buffer` duplicated at bottom for zero-jump wraparound).
5. **Subtle Environmental Motion (Synced to the Same 60-Frame Loop):**
   - Monitor screen casts a 2-state subtle glow pulse on the desk edge.
   - Cat's pixel `z` / `Z` gently bobs 4px vertically over the 60-frame cycle.
6. **GIF Size Budget:** Because 80% of the canvas is static pixel art with < 48 total colors, Pillow's `optimize=True` with a global 64-color adaptive palette (no dithering, `dither=Image.NONE`) keeps the entire `960 × 496` animated hero GIF under **180–350 KB** (well below GitHub's 10 MB camo limit and instant to load).

---

## 9. Pixelated `Y` Identity Specification

In `ref.png`, the letter **`Y`** inside `SHRIYASHTHECHAMP` stands out as a crisp, symmetrical, retro-arcade anchor. We formalize this into Shriyash's personal **Pixel `Y` Monogram** (representing Shri**y**ash).

### Canonical `7 × 7` Pixel Matrix
```text
█ . . . . . █
█ █ . . . █ █
. █ █ . █ █ .
. . █ █ █ . .
. . . █ . . .
. . . █ . . .
. . . █ . . .
```
- **Colorway:** Terminal green `#64B75D` (primary dark mode) / `#1A7F37` (light mode), with a cream `#ECE9E1` variant for the hero desk mug.
- **Intentional Placements (Strictly Limited to 4 High-Signal Spots):**
  1. **Hero Desk Mug:** Tiny 5×5 pixel `Y` stamped onto the cream mug beside the monitor.
  2. **Section Separator Accent:** Centered inside a subtle dashed horizontal rule between major dashboard bands (static SVG, or a gentle 3-second opacity pulse via CSS `@keyframes`).
  3. **Custom Pixel Avatar Badge:** Subtle corner watermark or pixel frame accent on the About panel avatar.
  4. **Footer Sign-Off:** Compact animated pixel `Y` beacon beside `SHRIYASH DESHMUKH · PUNE, IN` at the bottom of the profile.
- **Anti-Pattern Rule:** Never spam the `Y` motif inside project descriptions, every table cell, or stats labels.

---

## 10. About Dashboard Specification

- **Dimensions:** `960 × 176` px SVG (`assets/generated/about-dark.svg` & `about-light.svg`), rendered via `<picture>` for theme awareness.
- **Layout:**
  - Outer card: `rx="12"`, fill `#161B22`, stroke `#272C35` (`1px`).
  - **Left Column (`x: 28..740`):**
    - `> ABOUT` in pixel green (`#64B75D`).
    - **Shriyash Deshmukh** (`@shriyashthechamp-hash`) in bold `#FFFFFF` (`26px`).
    - Authentic 1-line identity: `Product-Focused Full-Stack & AI/ML Engineer · B.Tech CS (AI/ML) '29, Newton School of Technology, Pune.`
    - Live metadata strip in `#9298A0`: `{followers} followers · {public_repos} repositories · ★ {total_stars} stars` (fetched live from GitHub REST/GraphQL).
  - **Right Column (`x: 780..932`):**
    - `116 × 116` px double-bordered pixel-art avatar frame (`#FFFFFF` outer border, `#161B22` gap, pixelated avatar generated by downsampling Shriyash's GitHub avatar to `16 × 16` nearest-neighbor or a custom pixel-art portrait).

---

## 11. Statistics Panel Specification

- **Dimensions:** `960 × 104` px SVG (`assets/generated/stats-dark.svg` & `stats-light.svg`).
- **Layout:** Single horizontal `#161B22` card (`rx="12"`, stroke `#272C35`) divided into 4 equal `240px` columns:
  1. **COMMITS** — `contributionsCollection.totalCommitContributions` (GraphQL; verified live value at audit: `205`).
  2. **PULL REQS** — `contributionsCollection.totalPullRequestContributions` (GraphQL; verified live value at audit: `12`).
  3. **STARS** — Sum of `stargazerCount` across all owned non-fork public repositories (GraphQL/REST; verified live value at audit: `0` — never inflated).
  4. **BEST STREAK** — Computed deterministically in Python from `contributionsCollection.contributionCalendar.weeks[].contributionDays[]` (longest consecutive run where `contributionCount > 0`, formatted as `{N}D`).
- **Data Integrity Rule:** Every number is computed solely from the GitHub GraphQL API response at workflow runtime. If a metric is `0`, it is rendered honestly as `0` (matching `ref2.png`).

---

## 12. Repository Card Specification

- **Grid Layout:** 2-column HTML `<table>` showcasing **exactly 5 featured repositories** (2 full 2-column rows for the first 4 projects, plus a visually balanced, centered final row for the 5th project card — never fabricating a 6th card to fill the grid). Each cell embeds a clickable `<a href="..."><picture>...</picture></a>` card SVG (`472 × 136` px).
- **Card Anatomy (Faithful to `ref2.png`):**
  - Surface `#161B22`, `1px` border `#272C35`, `rx="12"`.
  - **Left Thumbnail (`96 × 96` px, `rx="8"`, inset `20px`):** Custom-designed pixel-art sprite standardized to `96 × 96` px (4:1 nearest-neighbor from supplied `384 × 384` artwork), distinctive to each of the 5 featured projects:
    - `HAQ_CONST` (`haq.png`) — Green pixel shield + voice waveform + white lotus (Teal/Emerald)
    - `TrueForge` (`forge-sentinel.png`) — Cyan `</>` shield + pixel anvil (Navy/Cyan)
    - `VYRA` (`vyra.png`) — Violet/lavender acoustic equalizer + resonance arcs (Violet/Indigo)
    - `SIH_26126` (`drishti.png`) — Cyan camera-eye + terrain road + green hills (Teal/Cyan)
    - `SIH2026` (`anvay.png`) — Amber radar reticle + pixel vehicle + sensor arcs (Amber/Gold)
  - **Right Content (`x: 134..452`):**
    - Repository name (`16px` bold `#FFFFFF`).
    - Concise verified description (`12.5px` `#9298A0`, max 2 lines — falls back to a curated `projects.json` manifest when a repo's GitHub description is blank, avoiding `ref2.png`'s generic `"A project in progress."`).
    - Bottom row (`y: 112`): Left-aligned green pixel star + live star count (`★ {stars}` in `#64B75D`); right-aligned pixel language dot/icon + primary language (`TypeScript`, `Python`, etc. in `#9298A0`).

---

## 13. Animation Architecture

| Technique | GitHub README Support | Where Used | Why Chosen |
| :--- | :--- | :--- | :--- |
| **Pillow Frame-Based GIF** | Full support (`<img>`) | **Hero Monitor Workspace** (`hero-workspace.gif`) | Only reliable way to render pixel-exact bitmap fonts (`$ git log --oneline`) scrolling smoothly inside a pixel-art illustration with zero font-loading issues across all browsers/OSes. |
| **CSS `@keyframes` / SMIL SVG** | Supported via `camo` proxy (JS stripped) | **Pixel `Y` Dividers, Footer Beacon, Subtle Section Accents** | Ultra-lightweight (< 3 KB), infinitely crisp vector scaling, supports `@media (prefers-reduced-motion: reduce)`. |
| **GitHub Actions SVG Generator (`Platane/snk`)** | Full support via `output` branch | **Contribution Grid Snake** | Authentically animates Shriyash's real GitHub contribution calendar in both dark and light palettes. |
| **External Typing SVG (`readme-typing-svg`)** | Supported (verified HTTP 200) | Optional secondary tagline strip | Reliable fallback, though optional since the Hero Monitor already provides primary motion. |

---

## 14. GitHub API Data Architecture

### GraphQL Query (Primary — 1 Request per Workflow Run)
Using GitHub's GraphQL endpoint (`https://api.github.com/graphql`) with the built-in `GITHUB_TOKEN`:
- `user(login: "shriyashthechamp-hash")`:
  - `followers { totalCount }`
  - `repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false)`: `name`, `description`, `stargazerCount`, `primaryLanguage { name color }`, `languages(first: 5) { edges { size node { name color } } }`, `updatedAt`, `url`
  - `contributionsCollection`: `totalCommitContributions`, `totalPullRequestContributions`, `contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }`

### REST API Supplement (Commit Feed for Monitor)
- `GET /users/shriyashthechamp-hash/events/public?per_page=100` → Extract `PushEvent` commit messages.
- Fallback for older/quiet periods: `GET /repos/shriyashthechamp-hash/{repo}/commits?per_page=5` across the top 5 most recently updated public repos.

### Authentication & Limitations
- **Default `GITHUB_TOKEN` (Zero Secret Setup):** Fully sufficient for all public repository metadata, public commits, stars, followers, and public contribution calendar data.
- **Private Contributions Limitation:** Default `GITHUB_TOKEN` only counts **public** contributions. Including private-repo contributions requires an optional Personal Access Token (`PROFILE_TOKEN` with `read:user`) — documented as an optional enhancement, never required for baseline operation.

---

## 15. GitHub Actions Architecture

```mermaid
flowchart TD
    T1[Schedule: Every 6 Hours] --> J1
    T2[Push to main] --> J1
    T3[Manual workflow_dispatch] --> J1
    J1[Checkout Repo & Setup Python 3.12] --> J2[Install Pillow + Requests]
    J2 --> J3[Run scripts/fetch_github_data.py]
    J3 --> J4[Run scripts/generate_hero.py]
    J4 --> J5[Run scripts/generate_dashboard.py]
    J5 --> J6{Any Generated Asset Changed?}
    J6 -->|No| J7[Exit Cleanly — No Empty Commit]
    J6 -->|Yes| J8[Commit & Push to main or generated branch]
```

- **Workflow File:** `.github/workflows/update-profile.yml` (plus existing `.github/workflows/snake.yml` for the contribution snake).
- **Schedule:** `0 */6 * * *` (every 6 hours) + `workflow_dispatch` + `push` on `scripts/**` or `data/projects.json`.
- **Permissions:** `permissions: contents: write`.
- **Caching:** Cache pip dependencies (`actions/cache@v4` keyed on `scripts/requirements.txt`).
- **Failure Handling:** If the GitHub API transiently fails (5xx/rate-limit), the script exits non-zero **before** overwriting `assets/generated/*`, preserving the last known-good rendered assets so the live profile never breaks.
- **Clean Git History:** Check `git diff --quiet assets/generated/` before committing; skip commit if nothing changed.

---

## 16. Asset Architecture

```text
shriyashthechamp-hash/
├── .github/
│   └── workflows/
│       ├── update-profile.yml         # Fetches GitHub data & regenerates pixel hero + dashboard
│       └── snake.yml                  # Generates light/dark contribution snake SVGs to output branch
├── assets/
│   ├── fonts/                         # Bundled SIL OFL .ttf fonts (Silkscreen, PressStart2P, JetBrainsMono)
│   ├── pixel-art/                     # Hand-crafted base room layers & 12x12 project pixel sprites
│   │   ├── room-base.png              # Static pixel workspace base (240x124 @ 4x)
│   │   ├── cat-frames/                # Sleeping cat z/Z frames
│   │   └── project-sprites/           # haq.png, forge-sentinel.png, vyra.png, drishti.png, anvay.png (5 projects, 96x96)
│   ├── motifs/                        # Pixelated Y identity assets
│   │   ├── y-divider-dark.svg
│   │   ├── y-divider-light.svg
│   │   ├── footer-dark.svg
│   │   └── footer-light.svg
│   └── generated/                     # Auto-generated by GitHub Actions (committed or output branch)
│       ├── hero-workspace.gif         # Animated pixel hero with live scrolling commits & language books
│       ├── about-dark.svg             # Live About panel (dark)
│       ├── about-light.svg            # Live About panel (light)
│       ├── stats-dark.svg             # Live 4-metric strip (dark)
│       ├── stats-light.svg            # Live 4-metric strip (light)
│       └── cards/                     # Generated project cards (dark + light SVGs)
├── data/
│   └── projects.json                  # Curated featured repo list, clean descriptions & sprite mappings
├── scripts/
│   ├── requirements.txt               # pillow, requests
│   ├── fetch_github_data.py           # GraphQL + REST data fetcher & streak calculator
│   ├── generate_hero.py               # Composites dynamic bookshelf + scrolling commit GIF
│   ├── generate_dashboard.py          # Generates About, Stats Strip, and Section Heading SVGs
│   └── generate_project_cards.py      # Generates 2-column project card SVGs with pixel sprites
├── DESIGN.md                          # This architecture & design blueprint
└── README.md                          # Final lightweight Markdown/HTML layout shell
```

---

## 17. Dependency Evaluation

| Dependency | Purpose | Advantages | Limitations / Reliability | Config Needed? |
| :--- | :--- | :--- | :--- | :--- |
| **Python + Pillow** *(Self-hosted in Actions)* | Render animated hero GIF & crisp bitmap text | 100% control, zero third-party uptime risk, exact pixel fidelity | Requires ~15s GitHub Actions run | None (pip in Actions) |
| **Bundled SIL OFL Fonts** (`Silkscreen`, `JetBrains Mono`) | Pixel headings, stats, terminal text | Immune to GitHub camo font blocking | Must be committed in `assets/fonts/` (~120 KB total) | None |
| **GitHub Actions `Platane/snk`** | Animated contribution snake | Real contribution data, dark/light SVGs, self-hosted on `output` branch | Requires initial push/dispatch to create `output` branch | `contents: write` |
| **skillicons.dev** *(Optional for Tech Stack)* | Clean grouped technology icons | Verified HTTP 200, light/dark themes | External service (mitigated by inline monospace fallback text) | None |
| **GitSkins** *(Optional / Reference)* | Repository map visualization | Live visual repo map | External third-party service; can be kept as an optional secondary section or replaced by our self-generated dashboard | None |
| **github-readme-stats** | ❌ **Rejected** | N/A | Verified **HTTP 503 Service Unavailable** during audit; replaced by our own self-generated `stats-*.svg` | N/A |

---

## 18. GitHub Rendering Limitations

1. **No JavaScript or Arbitrary `<style>` in Markdown:** All interactivity is limited to clickable `<a>` links, `<details>` toggles, CSS/SMIL inside SVGs, and animated GIFs.
2. **Camo Proxy Font Stripping:** External `@import` Google Fonts inside SVGs fail to load on GitHub; all pixel typography must be rasterized (Pillow) or converted to SVG `<path>`/`<rect>` geometry.
3. **Aggressive Image Caching:** GitHub's camo proxy caches images by URL. Committing regenerated assets to the repo updates raw URLs on each commit SHA, while branch-pinned `raw.githubusercontent.com` URLs refresh within minutes.
4. **No `foreignObject` Reliability:** SVG `<foreignObject>` HTML blocks are stripped or broken by GitHub's SVG sanitizer — all SVG cards must use pure `<rect>`, `<path>`, `<text>`, and `<image>` (data-URI embedded PNG sprites).
5. **10 MB Asset Ceiling:** GitHub camo refuses to proxy images > 10 MB; our animated hero GIF is budgeted strictly under **350 KB**.

---

## 19. Responsive Layout Strategy

- **Full-Width Fluid Scaling:** All hero, About, Stats, and Section Heading assets use `width="100%"` with clean `viewBox` attributes so they scale proportionally from `1280px` desktop monitors down to `375px` mobile viewports.
- **2-Column Project Grid:** Uses a clean HTML `<table>` with `width="50%"` per cell on desktop. Because each card SVG (`472 × 136`) has large, high-contrast typography and generous padding, it remains legible even when scaled down on narrow viewports.
- **Theme Switching:** Every dashboard SVG provides paired `light` and `dark` variants via `<picture><source media="(prefers-color-scheme: light)" ... /><img ... /></picture>`. The hero workspace GIF intentionally remains dark-navy (cozy night/studio room) with subtle rounded framing that looks natural on both light and dark GitHub backgrounds.

---

## 20. Accessibility Considerations

- **Contrast Compliance:** Primary text (`#FFFFFF` on `#161B22` = **17.4:1**), body text (`#D0D7DE` on `#161B22` = **12.1:1**), terminal green (`#64B75D` on `#161B22` = **7.6:1**), and muted metadata (`#9298A0` on `#161B22` = **5.9:1**) all exceed WCAG AA (4.5:1).
- **Descriptive `alt` Text:** Every `<img>` tag carries meaningful `alt` text (and decorative dividers use `alt=""`).
- **Motion Sensitivity:**
  - All CSS/SMIL SVGs include `@media (prefers-reduced-motion: reduce)` rules.
  - The Hero GIF scrolls calmly (~8.3 FPS, smooth slow drift, zero strobing or rapid flashing).

---

## 21. Performance & Asset Optimisation

| Asset | Target Max Size | Optimization Technique |
| :--- | :--- | :--- |
| `hero-workspace.gif` | **< 350 KB** | 64-color global palette, `dither=Image.NONE`, `optimize=True` (frame delta encoding) |
| `about-*.svg` & `stats-*.svg` | **< 12 KB** each | Pure vector rects + minimal paths, no embedded bloat |
| Project Card SVGs (×5 × 2 themes) | **< 24 KB** each | Standardized `96 × 96` pixel sprites embedded cleanly as base64 PNGs inside crisp vector cards |
| Total Initial Page Payload | **< 600 KB** | Faster than a single unoptimized screenshot |

---

## 22. Implementation Roadmap

1. **Milestone 1 — Foundations & Fonts:** Add SIL OFL pixel fonts (`Silkscreen`, `JetBrains Mono`), `data/projects.json`, and `scripts/fetch_github_data.py`; verify live GraphQL/REST output for `shriyashthechamp-hash`.
2. **Milestone 2 — Pixel-Art Room & Monitor GIF Engine:** Build the `240 × 124` logical pixel-art workspace renderer (`scripts/generate_hero.py`) with dynamic language bookshelf, custom `Y` mug, and live scrolling `$ git log --oneline` GIF export.
3. **Milestone 3 — Dashboard & Project Card Generators:** Build `scripts/generate_dashboard.py` (About panel, 4-metric Stats strip, `> SECTION` dashed headings) and `scripts/generate_project_cards.py` (5 flagship cards with standardized `96 × 96` pixel sprites in both light & dark themes, laid out in 2 columns with the 5th card centered on the final row).
4. **Milestone 4 — Pixelated `Y` Identity & README Assembly:** Create `assets/motifs/` (pixel `Y` dividers & footer), wire everything into a clean, minimal `README.md` covering all 9 profile sections (Hero, About, Stats, Featured Projects, Tech Stack, Contributions/Snake, Open Source, Achievements, Connect).
5. **Milestone 5 — Automation & QA:** Configure `.github/workflows/update-profile.yml`, run full local end-to-end generation, verify file sizes, contrast, XML validity, GIF looping, and light/dark rendering before committing.

---

## 23. Acceptance Criteria

- [ ] **Visual Fidelity:** Hero workspace clearly echoes `ref.png`'s cozy dark-navy pixel-art studio, and dashboard cards match `ref2.png`'s `#161B22` surface, `#272C35` borders, `#64B75D` terminal-green headings, and 2-column card rhythm.
- [ ] **Real Data Only:** Monitor commits, bookshelf language proportions, followers, repo count, stars, PRs, and best streak are 100% fetched from `shriyashthechamp-hash`'s live GitHub API — zero fabricated numbers or placeholder `"A project in progress."` descriptions.
- [ ] **Smooth, Lightweight Animation:** `hero-workspace.gif` loops seamlessly with real scrolling commits and stays under **350 KB**.
- [ ] **Cohesive Pixel `Y` Signature:** The canonical 7×7 pixel `Y` motif appears intentionally across the 4 specified anchor points without visual clutter.
- [ ] **Dual Theme Support:** All dashboard SVGs switch cleanly between dark and light GitHub themes via `<picture>`.
- [ ] **Zero Paid Dependencies:** Everything builds and updates automatically via free GitHub Actions using default `GITHUB_TOKEN`.
- [ ] **Full QA Pass:** Zero broken links, zero XML/SVG errors, valid workflow YAML, and WCAG AA contrast across all text layers.
