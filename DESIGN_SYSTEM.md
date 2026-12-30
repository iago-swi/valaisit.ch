# ValaisIT.ch — design system

The reference for how the site looks and why. The source of truth for values is [site/css/style.css](site/css/style.css); this file explains the intent so that new pages and components stay consistent. File paths below are relative to `site/`, except where a path starts with `assets/`.

## Origin and character

The site is the online twin of the printed notice (*Aushang*) that hangs in the village shop. Someone who saw the paper version must recognise the site at a glance, and the other way round. The notices are generated from `print/build.py` with the same tokens, slogans and pictures as the site ([print/README.md](print/README.md)).

- **Friendly, local, a little funny.** The audience is village residents, many of them not at ease with technology. Nothing should look corporate or "techy".
- **Paper, ink, one red.** A light paper background, near-black text, and Valais red as the only accent.
- **The animals carry the humour.** Colour and playfulness come from the two animal illustrations; everything around them stays quiet.
- **Light theme only.** There is no dark mode.

## Colour tokens

Defined in `:root` in `css/style.css`. Always use the variable, never the raw value.

| Token | Value | Use |
|---|---|---|
| `--paper` | `#F5F3EE` | Page background (notice-board paper) |
| `--white` | `#FFFFFF` | Pills, form fields, text on dark or red |
| `--ink` | `#16171D` | Text, borders, solid buttons, contact panel |
| `--coal` | `#24262F` | Form panel inside the ink contact panel |
| `--red` | `#C8102E` | Valais red: accent word in the title, sticker, red button, focus ring |
| `--red-d` | `#A50D26` | Hover state of red buttons |
| `--muted` | `#555761` | Secondary text (descriptions, footer) |
| `--rule` | `rgba(22, 23, 29, 0.16)` | Thin separator between sections |
| `--sky` | `#9CC3E6` | Behind a picture while it loads |
| `--ok` | `#9BE3B0` | Form feedback on the dark panel: message sent |
| `--err` | `#FFB3BE` | Form feedback on the dark panel: message not sent |

Translucent tints are mixed from a token (`color-mix(in srgb, var(--white) 82%, transparent)`), never written as a raw colour.

Rules:

- Red is an accent, not a surface colour. It appears on one word of the main title, the sticker, the primary contact button and link underlines. Do not add red backgrounds elsewhere.
- No gradients, no shadows. Depth comes from the ink panel and the rounded pictures only.

## Typography

Two families: **Space Grotesk 700** (`--display`) and **Inter 400 / 600 / 700** (`--body`). Both are served from the site itself (`fonts/`, Latin subsets, declared with `@font-face` at the top of `css/style.css`), not from Google Fonts: no visitor data leaves the server, and the pages preload the two files.

| Role | Family | Size | Notes |
|---|---|---|---|
| Main title (`.hero h1`) | Space Grotesk 700 | `clamp(2.125rem, 8.6vw, 4.75rem)` | line-height 0.98, letter-spacing -0.035em |
| Section heading (`.h2`) | Space Grotesk 700 | `clamp(1.5rem, 3vw, 2.125rem)` | line-height 1.1, max 20em wide |
| Card slogan (`.duo h2`) | Space Grotesk 700 | `clamp(1.0625rem, 2.1vw, 1.5rem)` | line-height 1.15 |
| Intro text (`.lede`) | Inter 400 | `clamp(1.0625rem, 1.9vw, 1.3125rem)` | max 31em wide |
| Body | Inter 400 | `1rem` | line-height 1.55 |
| Label (`.label`) | Inter 700 | `0.8125rem` (0.75rem on cards) | uppercase, letter-spacing 0.16em |
| Buttons, pills | Inter 600 | `1rem` | |
| Sticker | Space Grotesk 700 | `clamp(1rem, 1.7vw, 1.1875rem)` | centred, two lines |

Rules:

- Headlines are sentence case. Uppercase is reserved for the small `.label`, as on the printed notice.
- The red word in the title (`<span class="red">`) is the notice's signature: "Computer**hilfe**" in German, "**Aide** informatique locale" in French, "Local computer **help**" in English. One red word per title, no more.
- Keep text lines under about 36em.
- Paragraphs use `text-wrap: pretty` (no single word alone on the last line), headings `text-wrap: balance`.

## Layout

- **Container:** `.wrap`, 1000px wide plus gutters. Gutter is 20px, 32px from 640px up.
- **Vertical rhythm:** `.band` gives each section `clamp(44px, 6.5vw, 84px)` of padding; `.band-rule` adds a thin line on top.
- **Alignment:** the page is centred on the two character cards. Centred: the hero (label, title, intro, buttons, sticker), the section headings, the card texts from 760px and the four "ways" from 1024px. The footer is centred too. Left-aligned: running text (the "also" descriptions, the two "about" paragraphs), the contact panel and the form.
- **Radii:** 28px (`--radius`) for the contact panel, 24px for pictures (20px on small screens), 20px for the form panel, 14px for the sticker, 12px for form fields, fully round (`999px`) for buttons, pills and the language switch.
- **Borders:** 2px solid ink for buttons, pills, the language switch and the top rule of the "ways" list.

Breakpoints (mobile first, `min-width`):

| From | What changes |
|---|---|
| 640px | Wider gutter, phone number appears in the header, lists go to two columns |
| 640px | The three contact-panel buttons go back to their normal size (below 640px they share one line, a little tighter; under about 350px the third one moves to a second line, a label never breaks) |
| 760px | Character cards go from rows to two columns side by side, texts centred; in the contact panel the sticker moves to the top right and the form spreads over the full width (name and phone/e-mail side by side) |
| 900px | The four "also" services sit in one row under their label; in "about" the heading spans the full width and the two paragraphs sit side by side below it |
| 1024px | The four "ways" sit in one row |

## Components

**Header** (`.site-header`) — brand "Valais<span>IT</span>.ch" with "IT" in red, phone number, and the DE/FR/EN switch (`.lang-switch`, current language filled with ink). Every link is at least 44px high.

**Hero** (`.hero`) — one centred column: small location label, main title, intro text, three buttons (call, WhatsApp, "Écrire à / E-Mail an contact@valaisit.ch") and the sticker below them. Below 400px the e-mail button drops its "Écrire à / E-Mail an" prefix (`.btn-prefix`) so it stays on one line.

**Sticker** (`.sticker`) — red, white bold text, rotated -4°. It carries the offer ("first diagnosis free"). One per screen area; it is the only tilted element.

**Buttons** (`.btn`) — pill shape, 46px minimum height.
- `.btn-solid`: ink background, the main action on a light background.
- `.btn-line`: outline, the secondary action.
- `.btn-red`: red, the main action inside the dark contact panel.

**Character cards** (`.duo`) — see "The two characters" below.

**Pills** (`.pill`) — white, 2px ink outline. Used for the extra services in the "also" section, each followed by one muted sentence. A pill never wraps (`white-space: nowrap`), so every pill has the same height.

**Ways list** (`.ways-list`) — four ways to get help, each with a line icon, a short heading and one sentence, separated by a 2px ink rule. No cards, no boxes.

**Contact panel** (`.contact-panel`) — the dark block from the notice: ink background, white text, the four ways to get help on two lines (two and two), name and phone number in large type, one line under the number saying that Philippe calls back (`.contact-callback`: "Nicht erreicht? Ich rufe Sie zurück." / "Pas de réponse ? Je vous rappelle."), three buttons (call, WhatsApp, e-mail; one line on phones), the sticker to their right (below the buttons on phones), and below them the form on a `--coal` panel with white fields, using the full width. One small line under the send button (`.form-note`) says what the details are used for and links to the privacy text.

**Legal page** (`.legal`, `de/impressum.html`, `fr/mentions-legales.html` and `en/legal-notice.html`) — imprint and privacy text in one left-aligned column of at most 42em, with the same header and footer as the main page. Linked from the footer and from the form note. Its texts describe what the site really does (Google Analytics only after consent, fonts served locally, the form sends an e-mail): update them when that changes.

**Footer** (`.site-footer`) — centred: the links on top (legal page, Facebook, the two other languages, back to top), the version line below them. Each link is 44px high. Below 580px the five links need two lines: the legal page and Facebook share the first one, and the dot after them (`.footer-sep`) is hidden, so that no dot hangs at the end of a line.

**Plain message pages** (`404.html`, and the answer of `contact.php` when JavaScript is off) — one or two `.h2` lines and a row of buttons (`.page-actions`), left-aligned, 24px below the text.

**Statistics question** (`.consent`, built by `js/consent.js`) — an ink panel with a white border at the bottom of the window, shown until the visitor answers. It does not block the page. Both answers are the same outline button: never make "yes" more prominent. The legal page has a button to change the answer.

**Icons** — inline SVG, 24×24 viewBox, stroke only (`stroke-width: 2`, round caps and joins), `currentColor`. No icon font, no filled icons. The one exception is the filled play triangle of the loop button.

## The two characters

Each main service has one animal, one picture and one pun per language. The pairing is fixed:

| Animal | Service | Picture | German slogan | French slogan | English slogan |
|---|---|---|---|---|---|
| Marmot | Artificial intelligence | `images/murmeltier-handy.webp` | KI-Boom verschlafen? Ich wecke Sie auf. | En hibernation face à l'IA ? Je vous réveille. | Sleeping on AI? I'll wake you up. |
| Valais Blacknose sheep | Computers | `images/schaf-laptop.webp` | Computer spinnt? Ich entwirre ihn. | Votre ordi, un sac de nœuds ? Je le détricote. | Computer just spinning? I'll untangle it. |

- **The pun belongs to the animal**, not to the device: the marmot sleeps and hibernates (*verschlafen*, to sleep through something, then *aufwecken*; *hibernation*, *réveiller*), the sheep gives wool: it is spun and untangled (*spinnen*, to spin yarn and, of a computer, to act up; *entwirren*; *sac de nœuds*, *détricoter*). If a picture or service changes, keep that link. The ibex and its puns (*bocken*, *rendre chèvre*) are gone since the switch to two characters.
- **In English** the same two ideas: *to sleep on something* is to overlook it, and the marmot wakes you up; *spinning* is the wheel that turns without end on a stuck computer and also what is done with wool, and the sheep untangles it.
- **Order:** marmot, sheep.
- **Phones** are no longer a character of their own: "Smartphone Android" / "Android-Handy" is the first of the four extra services (pills).
- **Slogan shape:** a question about the problem, then a short first-person answer. On the cards and notices the answer always starts on a new line (`<br>` after the question mark), so no word is left alone on the second line. The German questions are short enough to hold on one line on a phone from 360px wide and on the A4 character notices; keep new slogans that short.
- **Pictures:** 760px wide WebP exports of 3:4 originals in the same 3D illustration style, each with a Valais landscape. Originals live in `assets/generated/images/` (not in the repository).
- **Loops:** on the cards each picture is a 5-second silent loop (`media/anim-marmotte.mp4`, `media/anim-mouton-laptop.mp4`, 760px wide, about 400 to 500 KB each) that starts from the still picture, which stays as its `poster`. The animal moves a little; the camera never moves. A small round button in the lower right corner of the picture (`.loop-toggle`, 32px disc, 44px touch area) pauses and restarts the loop, and a click on the picture does the same.
- **Group banners** (`.banner`, 16:9, 1600px wide WebP, rounded like the contact panel): `images/duo.webp` (the marmot and the sheep together in a meadow, closing the page after the contact panel; also the source of the Open Graph image `images/og.jpg`) and `images/marmotte-404.webp` (the marmot lost with a map, on the 404 page).
- New pictures and loops are made with Higgsfield from the pictures above as references, so that the characters keep their faces. Originals are kept in `assets/generated/images/` and `assets/generated/videos/`, and listed in `assets/generated/SOURCES.md`.
- **Card layout** (`.duo`): label, slogan, one line of detail. Below 760px the picture sits left (40%, 3:4) and the text right; from 760px up the two cards sit side by side in two centred columns of at most 340px with a wide gap, the picture on top shown whole at 3:4 (the mountain top stays visible).

**Portrait** (`.portrait`) — a round photo of Philippe beside the heading of the section about him (`.about-head`), the pair centred (`images/philippe-noth.webp`, 480px square, upscaled from a tight crop of `assets/input/images/philippe-noth.jpg`). White 3px ring with a 2px ink outline. 88px on phones, up to 132px on wide screens. The printed notices show it beside the title.

## Motion

Two kinds of motion, nothing else:

- **The sticker** is "stamped" onto the page on load (`@keyframes stamp`, 0.45s after a 0.6s delay). Buttons have a 0.15s colour transition on hover.
- **The two character loops** play silently on the cards. Their motion is small and stays inside the picture.

`prefers-reduced-motion` switches all of it off: the sticker appears in place and `js/script.js` starts the loops paused on their poster (the button can still play them). Every visitor can pause a loop with its button.

Do not add scroll animations, fade-ins or hover effects on cards.

## Voice and language

- **Three languages, mirrored:** German (`de/`, Swiss spelling: "ss" instead of "ß"), French (`fr/`, Swiss usage: "natel" for mobile phone) and English (`en/`, British spelling, for visitors and residents who read neither; the phone number is written +41 79 305 53 50 there, for foreign phones). Every text change goes into all three. The printed notices exist in German and French only.
- **Tone:** first person, warm, plain words, no jargon. Formal address (*Sie* / *vous*).
- **French typography:** narrow no-break space (`&#8239;`) before `?`, `!` and `:`; typographic apostrophe `’`; en dash with spaces for asides.
- **Buttons say what they do:** "079 305 53 50 anrufen", "Nachricht senden".

## Accessibility

- Visible keyboard focus everywhere: 3px red outline (white inside the dark panel).
- Every picture has a descriptive `alt` text in the page's language.
- French text on a German page is marked with `lang="fr"`.
- Text contrast: ink on paper and white on ink or red only; muted grey is for secondary text at body size or larger.
- Pages must not scroll sideways at any width from 320px up.
- Links and buttons are at least 44px high, except links inside a sentence.
- Anything that moves for more than five seconds can be paused (the loop buttons).
