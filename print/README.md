# Aushang — printed notices

The paper twin of the website: A4 and A5 notices with tear-off strips, to hang in the village shop and on notice boards. Same colours, fonts, pictures, slogans and phone number as the site ([DESIGN_SYSTEM.md](../DESIGN_SYSTEM.md)).

`build.py` makes six A4 notices (and their A5 versions, see below):

| | German | French |
|---|---|---|
| Both characters (2 pictures) | `Aushang_Computerhilfe_Duo_2Bilder` | `Annonce_Aide_informatique_Duo_2images` |
| Marmot — AI | `Aushang_Computerhilfe_Murmeltier` | `Annonce_Aide_informatique_Marmotte` |
| Sheep — computers | `Aushang_Computerhilfe_Schaf` | `Annonce_Aide_informatique_Mouton` |

The older notices with three characters (ibex, marmot, sheep) are no longer generated; their last PDFs are kept in `archive/annonces-3-animaux/` (private, not in this repository), the trio ones renamed `…_Trio_3Bilder` / `…_Trio_3images`. Only the two-character notices are used from now on.

Each notice has the location label, the title with Philippe's small round portrait at its right, the short intro text with the red sticker beside it, the character card(s), the extra services, the dark contact panel ("Auch bei Ihnen zu Hause" / "Aussi chez vous", name, phone number, "WhatsApp · contact@valaisit.ch · valaisit.ch" and a QR code to valaisit.ch, captioned "Webseite" / "Site web"), the month of printing in small grey type under the panel ("Januar 2027" / "janvier 2027"), and ten strips with "Computerhilfe" / "Aide informatique", "IT Support" for English speakers, the phone number and ValaisIT.ch.

All six notices also come in **A5**, for boards with little room: same file name with `_A5` at the end. Each PDF is a landscape A4 sheet with two copies side by side, and A5 has seven strips of the same size as on A4. The duo A5 is a lighter notice, so that the small sheet is not crowded: the two pictures with their label and slogan (no detail text), the extra services as one line of text instead of pills, and wider margins. The A5 with the complete content of the A4 duo, in small type, is still made: `Aushang_Computerhilfe_Duo_2Bilder_A5_komplett` and `Annonce_Aide_informatique_Duo_2images_A5_complet`. The character A5 notices are built like the A4 ones: the text at the top of the left column, the other character and all four extra services as pills at its bottom, and the picture on the right, a little smaller than the column is tall (47 mm wide), so that the text beside it takes two lines and the pills have air around them. On these A5 notices the service of the notice itself stands above the slogan in a pill as well, so that all six services read as one list. That makes 14 PDFs in all.

The QR code is 20 mm wide on A4 and 17 mm on A5. It sits on a white tile that leaves a margin of four modules (the small squares of the code) around it, as the QR standard asks, so that a phone finds it on the dark panel. On A5 a larger code would take height from the pictures.

The slogans are sized so that their question holds on one line: on the A4 character notices the German slogan is a little smaller than the French one, on the A5 ones the French slogan is a little smaller than the German one.

## Building

```powershell
pip install segno playwright
python -m playwright install chromium
python print/build.py
```

- HTML pages go to `print/build/`, the PDFs to `print/pdf/`. Only the two notices that go to the print shop are in the repository: `Aushang_Computerhilfe_Murmeltier_A5.pdf` and `Aushang_Computerhilfe_Schaf_A5.pdf` (German, A5, one picture each). Commit them again when they change.
- `--html-only` writes the HTML pages without the PDFs, to check them in a browser.
- The fonts come from Google Fonts, so the build needs a network connection. Offline, `--fonts DIR` takes a folder with `space-grotesk-latin-700-normal.woff2` and `inter-latin-400/500/600/700-normal.woff2`.

Print at 100 % ("actual size") on A4, both formats. Cut the A5 sheets in two along the thin dashed line in the middle. The strips are 21 mm wide and 45 mm high, cut along the dashed lines.

## Changing a text

All texts are in the `T` table at the top of `build.py`, one block per language. They mirror the website: change a slogan, label or the phone number in `site/de/index.html`, `site/fr/index.html` and `DESIGN_SYSTEM.md` first, then here, so that the paper and the site stay the same.

The month of printing is the `printed` entry of each language in the same table ("Januar 2027", "janvier 2027"). It is a fixed text, not today's date: set it for each new printing. The notices carry this month and no version number.

The pictures are the web exports in `site/images/` (760 px wide), shown uncropped at 3:4. That is enough for A4 print at the sizes used here.
