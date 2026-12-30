# Aushang — printed notices

The paper twin of the website: A4 and A5 notices with tear-off strips, to hang in the village shop and on notice boards. Same colours, fonts, pictures, slogans and phone number as the site ([design-system.md](../design-system.md)).

`build.py` makes six A4 notices:

| | German | French |
|---|---|---|
| Both characters (2 pictures) | `Aushang_Computerhilfe_Duo_2Bilder` | `Annonce_Aide_informatique_Duo_2images` |
| Marmot — AI | `Aushang_Computerhilfe_Murmeltier` | `Annonce_Aide_informatique_Marmotte` |
| Sheep — computers | `Aushang_Computerhilfe_Schaf` | `Annonce_Aide_informatique_Mouton` |

The older notices with three characters (ibex, marmot, sheep) are no longer generated; their last PDFs are kept in `archive/annonces-3-animaux/` (private, not in this repository), the trio ones renamed `…_Trio_3Bilder` / `…_Trio_3images`. Only the two-character notices are used from now on.

Each notice has the location label, the title with Philippe's small round portrait at its right, the short intro text with the red sticker beside it, the character card(s), the extra services, the dark contact panel (name, phone number, "WhatsApp · contact@valaisit.ch · valaisit.ch" and a QR code to valaisit.ch), and ten strips with "Computerhilfe" / "Aide informatique", "IT Support" for English speakers, the phone number and ValaisIT.ch.

All six notices also come in **A5**, for boards with little room: same file name with `_A5` at the end. Each PDF is a landscape A4 sheet with two copies side by side, and A5 has seven strips of the same size as on A4. The duo A5 has the same content as the A4, with smaller pictures and type. The character A5 notices list only the other character and Android phones as extra services.

## Building

```powershell
pip install segno playwright
python -m playwright install chromium
python print/build.py
```

- HTML pages go to `print/build/`, the PDFs to `print/pdf/`. Neither is in the repository.
- `--html-only` writes the HTML pages without the PDFs, to check them in a browser.
- The fonts come from Google Fonts, so the build needs a network connection. Offline, `--fonts DIR` takes a folder with `space-grotesk-latin-700-normal.woff2` and `inter-latin-400/500/600/700-normal.woff2`.

Print at 100 % ("actual size") on A4, both formats. Cut the A5 sheets in two along the thin dashed line in the middle. The strips are 21 mm wide and 45 mm high, cut along the dashed lines.

## Changing a text

All texts are in the `T` table at the top of `build.py`, one block per language. They mirror the website: change a slogan, label or the phone number in `site/de/index.html`, `site/fr/index.html` and `design-system.md` first, then here, so that the paper and the site stay the same.

The pictures are the web exports in `site/images/` (760 px wide), shown uncropped at 3:4. That is enough for A4 print at the sizes used here.
