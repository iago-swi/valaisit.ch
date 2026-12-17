# Aushang — printed notices

The paper twin of the website: A4 notices with ten tear-off strips, to hang in the village shop and on notice boards. Same colours, fonts, pictures, slogans and phone number as the site ([design-system.md](../design-system.md)).

`build.py` makes eight notices:

| | German | French |
|---|---|---|
| The three characters | `Aushang_Computerhilfe_Trio` | `Annonce_Aide_informatique_Trio` |
| Ibex — computers | `Aushang_Computerhilfe_Steinbock` | `Annonce_Aide_informatique_Bouquetin` |
| Marmot — phones | `Aushang_Computerhilfe_Murmeltier` | `Annonce_Aide_informatique_Marmotte` |
| Sheep — AI | `Aushang_Computerhilfe_Schaf` | `Annonce_Aide_informatique_Mouton` |

Each notice has the location label, the title, the intro text, the character card(s), the extra services, the dark contact panel with the red sticker, and ten strips with "Computerhilfe" / "Aide informatique", the phone number and ValaisIT.ch.

## Building

```powershell
pip install playwright
python -m playwright install chromium
python aushang/build.py
```

- HTML pages go to `aushang/build/`, the PDFs to `resources/aushang/`. Neither is in the repository.
- `--html-only` writes the HTML pages without the PDFs, to check them in a browser.
- The fonts come from Google Fonts, so the build needs a network connection. Offline, `--fonts DIR` takes a folder with `space-grotesk-latin-700-normal.woff2` and `inter-latin-400/500/600/700-normal.woff2`.

Print at 100 % ("actual size") on A4. The strips are 170 px (45 mm) high, cut along the dashed lines.

## Changing a text

All texts are in the `T` table at the top of `build.py`, one block per language. They mirror the website: change a slogan, label or the phone number in `de/index.html`, `fr/index.html` and `design-system.md` first, then here, so that the paper and the site stay the same.

The pictures are the web exports in `images/` (760 px wide), shown uncropped at 3:4. That is enough for A4 print at the sizes used here.
