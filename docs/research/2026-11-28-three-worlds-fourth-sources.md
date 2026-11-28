# Sources for the fourth three-worlds design (BOM-109), 2026-11-28

**The question.** The third design missed its known-text check: 4 of 8 known texts passed.
The diagnosis (per feature, per world, per row) showed that the **Mesoamerica world is thin**.
Its native row has five short texts, most stating a feature 0 or 1 times. Its outsider
eyewitness row has only Solís, because Díaz and Gage are known texts and cannot be references.
Its outsider-books row has four texts. Horses, wheat, coins, brass, metal plates, mounds, the
ball game and bloodletting came out *unsettled* in Mesoamerica because too few texts stated
them. This note lists the English sources that could fill those rows. For each it gives the
row, length, public-domain basis, whether we hold it, and where to get it.

**What this note does not do.** It changes no code, config or texts list. The choices below
(which texts, which cuts) are for the owner and for the fourth design's card.

## How the copyright status was checked

- US works published before 1931 are public domain.
- Works from 1931 to 1963 were searched by title, author and translator in the Stanford
  Copyright Renewal Database. This is the same check used for Roys 1933. Our copy is
  `data/corpus/lab/sources/copyright/stanford_copyright_renewals_20170427.csv.zip` (renewals of
  books registered 1923-1963). The searches were run 2026-11-28.
- "No renewal found" means public domain in the US, as with Roys.

Renewal search results:

| Work | Renewal | Status |
| --- | --- | --- |
| Landa, tr. Gates, *Yucatan before and after the Conquest* (Maya Society, 1937) | none found | public domain |
| Landa, ed. Tozzer, *Landa's Relación* (Peabody Papers 18, 1941) | none found (other Peabody Papers volumes were renewed, e.g. v. 22; v. 18 was not) | public domain |
| Sahagún, tr. F. Bandelier, *A History of Ancient Mexico* (Fisk Univ. Press, 1932; Books 1-4) | none found | public domain |
| Motolinía, tr. Foster (Cortés Society, 1950) and tr. Steck (1951) | none found | public domain |
| Roys, *The Indian Background of Colonial Yucatan* (Carnegie, 1943) | none found | public domain |
| Zorita, tr. Keen, *Life and Labor in Ancient Mexico* (1963) | none found | public domain (likely) |
| Recinos, Goetz and Morley, *Popol Vuh* (1950) | **R682965** (1977) | copyrighted |
| Recinos and Goetz, *Annals of the Cakchiquels* and *Title of the Lords of Totonicapán* (1953) | **RE086638** (1981) | copyrighted |
| Makemson, *Book of the Jaguar Priest* (Chilam Balam of Tizimin, 1951) | **RE042576** (1979) | copyrighted |
| Gann and Thompson, *History of the Maya* (1931) | **R228978** | copyrighted |
| Thompson, *Mexico before Cortez* (1933) | **R272242** | copyrighted |
| Vaillant, *Aztecs of Mexico* (1941) | **R442553** | copyrighted |
| Morley, *The Ancient Maya* (1946) | **R579988** | copyrighted |
| Thompson, *Rise and Fall of Maya Civilization* (1954) | **RE137862** | copyrighted |
| Anderson and Dibble, *Florentine Codex* | renewed volume by volume | copyrighted |

## Candidates by row

Word counts are whitespace tokens of the text as held or downloaded. They include
introductions, notes and OCR noise unless the cut is given.

**Paths.**
- "Downloaded" means fetched 2026-11-28 into `data/corpus/lab/sources/setting/<folder>/`. Each
  file is kept exactly as served (Internet Archive OCR text). Its URL, date and SHA-256 are in
  `data/corpus/lab/sources/setting/SOURCES.md`.
- `lib:` ids are works already in the library (`data/catalog/catalog.parquet`).

**Marker hits.** The "hits" column gives raw marker counts in the downloaded file. The order is
horses / wheat / coin-money / brass-bronze-copper / mounds / ball / bloodletting / cacao. These
are not attributed: the model's reading decides whose the thing is. The counts only show what
a text talks about.

### Mesoamerica, native row (translations of native writing or native pictorial records)

| Title | Translator / year | Words | Public-domain basis | Held / where | Voice and risks |
| --- | --- | --- | --- | --- | --- |
| Codex Mendoza, "The History of the Mexican Nation, described in pictures by the Mexican Author..." (Purchas, *Pilgrimes* III, bk 5, ch. 7) | English 1625 from the Spanish interpreter's gloss | about 15-20k (the chapter only; the volume is 1.17M) | 1625 | **held** `lib:tcp:A71305`, chapter VII at about character 5,959,664 | Native tribute rolls, annals and daily life, read through a Spanish gloss. Tribute lists name cotton mantles, feathers, cacao, greenstone and copper axes. Needs a start/end cut like Roys's. |
| The same Codex Mendoza, plus Codex Telleriano-Remensis and Codex Vaticanus A (Ríos) interpretations | Kingsborough, *Antiquities of Mexico* vol. 6 (1831) | 455k for the volume; the interpretations are a fraction of it | 1831 | **downloaded** `kingsborough_antiquities_v6_1831/` | Colonial glosses of native codices. The volume also carries **Kingsborough's own footnotes arguing that the Mexicans were Israelites**: they must be cut out, or they will make Israelite descent and Hebrew rites look "present" in Mesoamerica. Raw hits: 28/0/27/41/8/6/12/4, and 12 "plates of gold". |
| *History of the Mexicans as Told by Their Paintings* (Historia de los Mexicanos por sus pinturas) | Henry Phillips Jr., Proc. Amer. Philos. Soc. 21 (1883) | about 21k as held (about 15k translation) | 1883 | **downloaded** `phillips_history_mexicans_paintings_1883/` | Based on native codices, written down by a friar in the 1530s. This file is a re-edition by Alec Christensen: read only Phillips's text and leave out Christensen's introduction. Mostly religion and annals; bloodletting is stated. |
| Codex Ramírez (Relación del origen de los indios) | Phillips, Proc. APS 21 (1884) | about 21k with notes | 1884 | **downloaded** `phillips_codex_ramirez_1884/` (JSTOR Early Journal Content) | Native-derived (the "Crónica X" tradition). Migration and annals; bloodletting is stated. |
| *The Güegüence* | Brinton 1883 (Library of Aboriginal American Literature 3) | 33.5k bilingual, about 10-15k English | 1883 | **downloaded** `brinton_gueguence_1883/` (Gutenberg 40559 via the Internet Archive) | A colonial Nahuatl-Spanish comedy-ballet from Nicaragua. Native voice, but colonial: mules, money and a Spanish governor would be stated as the native people's own. No marker hits. Low value. |
| Sahagún, *A History of Ancient Mexico* (Books 1-4) | Fanny Bandelier 1932 | about 120k (est.) | 1932, no renewal | **not open anywhere found**: Internet Archive has only the 1971 reprint, lending-only (`historyofancient0000fray`) | Built from native informants (gods, feasts, sacrifice, bloodletting, rulers). It belongs in this row or the eyewitness row: decide on the card. **To buy or borrow** (Blaine Ethridge 1971 or Rio Grande Press 1976 reprints; price not checked). |
| Popol Vuh, Recinos/Goetz/Morley 1950; Annals of the Cakchiquels with the Title of Totonicapán 1953; Makemson's Tizimin 1951 | | | **renewed: copyrighted** | not held | Only as private copies, never in a public file. The Totonicapán title has no public-domain English. |
| Ixtlilxóchitl, Tezozomoc, Chimalpahin | | | | Spanish only before 1931 (Kingsborough vol. 9) | No public-domain English exists: **not available**. |

### Mesoamerica, outsider eyewitness row

| Title | Translator / year | Words | Public-domain basis | Held / where | Voice and risks |
| --- | --- | --- | --- | --- | --- |
| Landa, *Relación de las cosas de Yucatán* | Tozzer 1941 | 326k as held (Landa about 50-60k; the rest is Tozzer's notes, bibliography and index) | 1941, no renewal | **downloaded** `tozzer_landa_relacion_1941/` | **The best single addition.** About the Maya themselves: food, cacao money, bloodletting, idols, calendar, buildings, and what they lacked. Tozzer's 1,154 notes sit on the same pages as Landa's text, so the cut is hard. Raw hits 27/3/46/34/37/14/12/95. |
| Landa, the same work | Gates 1937 | about 60k | 1937, no renewal | sacred-texts.com, `https://sacred-texts.com/nam/maya/ybac/ybac00.htm`, returns 403 to programs (Cloudflare; `archive.sacred-texts.com` too). The Internet Archive has only the 1978 Dover reprint, lending-only. | Clean text with no notes mixed in. **The owner can save the chapter pages by hand** in a browser (`sources_by_hand.json` pattern). |
| Cortés, five letters of relation | MacNutt 1908, 2 vols | 125k + 133k with introductions | 1908 | **downloaded** `macnutt_cortes_letters_1908/` (Folsom 1843 is the alternative: `despatchesofhern00cort`) | **Díaz risk, high**: most of the text is the Spaniards' own campaign, with horses 48 + 142. The second letter's Tenochtitlan market list is rich in native goods ("gold, silver, lead, brass, copper, tin", cacao). That list could make brass "present" in Mesoamerica by translation choice. Use letter 2 alone, or all with care. |
| *Narrative of some things of New Spain* (the Anonymous Conqueror) | Saville 1917 (Cortés Society) | 12k with introduction | 1917 | **downloaded** `saville_anonymous_conqueror_1917/` | About the natives (dress, arms, food, temples). Too short for the 30k "absent" rule, but it can state presence. |
| Alvarado, *An Account of the Conquest of Guatemala in 1524* | Mackie 1924 (Cortés Society) | 29k, with the Spanish facing text | 1924 | **downloaded** `mackie_alvarado_guatemala_1924/` | Mostly Spanish campaigning (horses 31). Low value. |
| Acosta, *Natural and Moral History of the Indies* | Grimston 1604 / Hakluyt reprint 1880 | 187k (1604) | 1604 / 1880 | **held** `lib:tcp:A22928`; 1880 at `setting/naturalmoralhist60acosrich`, `...61acosrich` | Acosta was in Mexico 1586-87. Books 4-7 cover plants and animals (no horses or sheep before the Spaniards), Mexican religion and history. **Peru risk**: much of the text is about the Inca, and the reader must not give Peruvian things to the Mexicans. |
| Las Casas, *Spanish Colonie* 1583; *Tears of the Indians* 1656; *Account* 1699 | | 53k / 28k / 94k | before 1700 | **held** `lib:tcp:A18098`, `A35553`, `A69842` | Mostly Spanish cruelties, Caribbean and Peru. **Díaz risk, high.** Low value for features. |
| Motolinía, *History of the Indians of New Spain* | Foster 1950 / Steck 1951 | about 100k | no renewal | lending-only on the Internet Archive (`motoliniashistor0000unse`, `historyofindians0000moto`) | A missionary eyewitness of native life and religion. **To buy or borrow** (price not checked). |
| Stephens, *Incidents of Travel in Central America, Chiapas and Yucatan* | 1841 | 137k + 154k | 1841 | **downloaded** `stephens_incidents_central_america_1841/` | An eyewitness of the ruins, but most of the text is 1839-40 travel among the Spaniards and the Indians of his own day (horses 93 + 108, mules). **Modern-period risk**: "whose" must separate the ancient builders from the Indians of 1840. Usable only with a tight subject line. |
| Tozzer, *A Comparative Study of the Mayas and the Lacandones* | 1907 | about 60k (est.) | 1907 | not downloaded: `comparativestudy00tozzrich` | Modern ethnography (1902-05): the same modern-period risk. Low. |

### Mesoamerica, outsider books row

| Title | Year | Words | Public-domain basis | Held / where | Notes |
| --- | --- | --- | --- | --- | --- |
| Clavigero, *History of Mexico* **vol. 2** (Cullen tr.) | 1787 | 201k | 1787 | **held** `lib:internet_archive:bim_eighteenth-century_the-history-of-mexico-c_clavigero-francesco-sav_1787_2` | Vol. 1 is already used. Vol. 2 has religion, government, agriculture, arts, trade (cacao and copper as money), metals, the Spanish conquest, and the Dissertations on animals, which discuss the absence of horses and beasts of burden. **Cheapest strong addition.** Either merge it with vol. 1 into one text or add it alone, so that one author does not count twice. The conquest books carry a Díaz risk. |
| Prescott, *History of the Conquest of Mexico*, **Book I only** ("View of the Aztec Civilization") | 1843 | about 66k (lines 2211-14157 of the file) | 1843 | **downloaded** `prescott_conquest_of_mexico_1843/` (vol. 1) | Explicitly states no horses, no iron, cacao and T-shaped tin pieces as money, and copper-tin bronze. Books II and later are the conquest (Díaz risk): leave them out. |
| Bancroft, *Native Races* **vol. 2 (Civilized Nations)** | 1875 | 310k | 1875 | **downloaded** `bancroft_native_races_v2_1875/` | The most encyclopedic: food, agriculture, commerce and money, metals, the ball game, bloodletting, architecture. Heavy Spanish and French footnotes (OCR noise). Raw hits 16/3/18/44/9/15/4/39. Vols. 3-5 (myths, antiquities, primitive history) are on the Internet Archive (`nativeraces03bancrich`, `india.history.resource.84930`, `...84931`) but were not fetched. |
| Joyce, *Mexican Archaeology* | 1914 | 117k | 1914 | **downloaded** `joyce_mexican_archaeology_1914/` | A modern survey of Mexico and the Maya: mounds (53), ball (36), copper (25). Close in kind to Spinden. |
| Peter Martyr, *De Orbe Novo*, **vol. 2 (Decades 4-8: Yucatán, Mexico)** | MacNutt 1912 | 142k | 1912 | **downloaded** `macnutt_de_orbe_novo_1912/` (vol. 1 too) | Eden's 1555 English (`lib:tcp:A20032`) holds only Decades 1-3, which are **Caribbean and Darien, not Mexico**: do not use Eden for this world. Martyr's Decades 4-5 describe Cortés's gifts and the natives' cacao money; they also carry a Díaz risk. |
| Gómara, *Pleasant Historie of the Conquest of the Weast India* | 1578 | 125k | 1578 | **held** `lib:tcp:A06340` | Cortés-centric (**Díaz risk, high**), with chapters on Mexican customs, market, money and calendar. |
| Herrera, *General History of the Vast Continent* (Stevens tr.) | 1725-26, 6 vols | very large | 1725 | not held; `bim_eighteenth-century_the-general-history-of-t_herrera-y-tordesillas-a_1725_1` to `_6` | Mostly Spanish deeds (Díaz risk). ECCO OCR. Low priority. |
| Ogilby, *America* | 1671 | 380k | 1671 | **held** `lib:tcp:A53222` | A compendium of the whole Americas: cut to its New Spain part. Medium. |
| Juarros, *Statistical and Commercial History of Guatemala* (Baily tr.) | 1823 | 142k | 1823 | **held** `lib:internet_archive:astatisticaland00bailgoog` | Includes the ancient Quiché and Cakchiquel kingdoms after Fuentes y Guzmán. The rest is modern statistics. Medium. |
| Conder, *Modern Traveller: Mexico and Guatimala* | 1825 | 98k | 1825 | **held** `lib:internet_archive:mexicoguatimala00cond` | A compilation with an ancient-Mexico part. Medium. |
| Humboldt, *Political Essay on the Kingdom of New Spain* | 1811 | 4 vols | 1811 | **held** (`lib:institutional_books:HXG8GE` and others) | Colonial economy (wheat, horses and silver of New Spain): **modern-period risk**. Low. |
| Spence, *Civilization of Ancient Mexico* (1912) and *Myths of Mexico and Peru* (1913) | 1912-13 | about 30k / 100k | before 1931 | not fetched: `civilizationanc00spengoog`, `mythsofmexicoper01spen` | Popular summaries. The 1913 book mixes in Peru. |
| Seler, Förstemann and others, *Mexican and Central American Antiquities* (BAE Bulletin 28) | 1904 | about 300k | 1904, US government | not fetched: `mexicancentralam00bowd` | Technical (calendar and codices). Low for daily-life features. |
| Roys, *Indian Background of Colonial Yucatan* | 1943 | about 80k | no renewal | lending-only (`indianbackground0000roys`) | Strong on Maya trade, cacao, slaves and copper bells. **To buy or borrow.** |
| Morley 1946; Vaillant 1941; Thompson 1954 | | | **renewed** | not held | They state features exactly, but only as private copies. Not recommended for a public test. |

### Near East and the 1820s

- **Near East.** It is not thin (10 native, 3 outsider books) and needs nothing new.
- **1820s newspapers.** This row states nothing because a 1,000-word window rarely holds two
  "have" mentions of one feature. That is a design problem (window size, or pooling a
  newspaper's pages into one text), not a sources problem. More pages would not help.
- **More 1820s texts already held but unused.** These may help the s_antiquities row:
  - Priest, *Wonders of Nature and Providence* (1826): `setting/wondersnaturean00priegoog`,
    horses 143 raw hits.
  - Cusick (1827): `setting/Ayer_251_I611_C9_1827`.
  - Bullock, *Descriptive Catalogue of the Exhibition Ancient and Modern Mexico* (1824):
    `lib:internet_archive:descriptivecata00Bull`, 12.7k words. It is a London print, so it
    fits "as Americans pictured it" only weakly.
  - Priest's *American Antiquities* (1833) is held but dated after 1830.

## Recommended set

Add five texts that are already held or now downloaded, and are mostly about the natives:

| Title | Row | Words read | Effect expected |
| --- | --- | --- | --- |
| Landa, Tozzer 1941 (or Gates 1937 when saved by hand) | outsider eyewitness | about 55k (Landa's text; drop the notes) | Cacao money, so coins absent or unsettled; bloodletting present; ball game; no horses or beasts of burden before the Spaniards. Brings this row from 1 text to 2 or more, which is the minimum for a value. |
| Clavigero vol. 2 (merge with vol. 1) | outsider books | 201k | Copper and tin, cacao as money, ball game, bloodletting, no horses. |
| Prescott 1843, Book I only | outsider books | about 66k | Horses absent, wheat absent, bronze present, coins absent (stated plainly). |
| Bancroft 1875, vol. 2 | outsider books | 310k | Ball game, bloodletting, money, metals, mounds and platforms: most of the disputed features. |
| Joyce 1914 | outsider books | 117k | Mounds, ball game, copper. |

Add two native-row texts so that the native row can reach 2+ stating texts on
religion, ritual and tribute features:

| Title | Row | Words read | Effect expected |
| --- | --- | --- | --- |
| Codex Mendoza (Purchas 1625 chapter; the cleaner English of the two) | native | about 15-20k | Tribute goods: cotton, feathers, cacao, greenstone, copper. Bloodletting and the schooling scenes. |
| *History of the Mexicans as Told by Their Paintings* (Phillips 1883) plus Codex Ramírez (Phillips 1884) | native | about 15k each | Bloodletting, sacrifice, migration, calendar. |

**These native texts are short.** None reaches 30,000 words, so the native row still cannot
show *absence* (horses, wheat, coins). It can now show presence. Absence in Mesoamerica has to
come from the eyewitness and outsider-books rows.

There is no public-domain English native text of 30,000+ words that we lack:
- Sahagún (Bandelier 1932) is public domain but unobtainable online.
- The Recinos translations are copyrighted.

**Optional, after reading the cuts:**
- Cortés letter 2 alone (the market and city descriptions). High Díaz risk.
- Peter Martyr vol. 2, Decades 4-5.
- Acosta 1604 Books 5-7 (Mexico only).

**Expected effect on the thin rows.**
- **Eyewitness row**: grows from 1 text to 2-3 (Solís, Landa, optionally the Anonymous
  Conqueror for presence).
- **Outsider-books row**: grows from 4 to 7-8 (Clavigero becomes two volumes, plus Prescott I,
  Bancroft 2 and Joyce).
- **Features likely to leave "unsettled"**: horses, wheat, coins and plough as *absent*;
  bloodletting, ball game and mounds/platforms as *present*.
- **Brass/bronze is the uncertain one.**
  - Prescott, Bancroft and Clavigero call the copper-tin alloy "bronze" or "tin and copper";
    MacNutt's Cortés says "brass".
  - Spinden and Joyce say copper only, late.
  - The value will depend on what the reader marks as the feature. **Check the marker words**
    before running.
- **Metal plates**: likely stays unsettled. Kingsborough's "plates of gold" are mostly
  ornaments, and the texts recommended here do not discuss written plates.

## Risks

1. **The Díaz problem: the Spaniards' own things.** High in Cortés, Gómara, Las Casas,
   Herrera, Alvarado, Peter Martyr, and the conquest books of Clavigero and Prescott. Low in
   Landa, the codex glosses, the Phillips texts, Bancroft vol. 2 and Joyce. Prefer cuts that
   leave out the conquest narrative (Prescott Book I; Clavigero books VI-VII and the
   Dissertations).
2. **The modern-period problem: Indians and colonists of the writer's own day.** Stephens,
   Tozzer 1907, Humboldt's *Political Essay*, the Güegüence, and the colonial parts of the
   native texts. Horses and money in a colonial native text read as "theirs".
3. **Peru mixed in.** Acosta, Spence 1913, Ogilby, Martyr: the subject line must name Mexico
   and Central America only.
4. **Interpolated modern theory.** Kingsborough's notes (Israelite descent) and Tozzer's 1941
   notes (scholarly commentary). Both must be cut out of the native or eyewitness text they sit
   beside, or the row stops meaning what it says.
5. **One author counted twice.** Clavigero vols 1 and 2, and Phillips's two translations, are
   from one hand each. Decide on the card whether a "text" is a work or a volume.
6. **OCR.**
   - Bancroft's and Tozzer's footnotes are dense and multilingual.
   - Kingsborough is 1831 print.
   - The TCP texts (Purchas, Gómara, Acosta) are keyed, so they are clean but use
     early-modern spelling ("cacao" as "cacaos", "maiz"). The marker words may need early
     spellings.
7. **Row labels are judgements.** The codex glosses and Sahagún are native records through a
   Spanish hand. Calling them "native" is a choice the card should state, and it should be
   made before any answer exists.

## What needs the owner

- **Save by hand** (Cloudflare blocks programs): Landa, tr. Gates 1937, from sacred-texts.com,
  chapter pages `https://sacred-texts.com/nam/maya/ybac/ybac00.htm` onward. It is public
  domain (no renewal). It would replace the note-laden Tozzer text.
- **To buy or borrow** (public domain, but no open scan; prices not checked):
  - Sahagún, tr. Bandelier, *A History of Ancient Mexico* (1932; reprints 1971 and 1976).
  - Motolinía, tr. Foster (1950) or Steck (1951).
  - Roys, *Indian Background of Colonial Yucatan* (1943).
- **Copyrighted, private copies only if wanted**:
  - Recinos, Goetz and Morley, *Popol Vuh* (1950).
  - Recinos and Goetz, *Annals of the Cakchiquels and Title of the Lords of Totonicapán*
    (1953).
  - Makemson, *Tizimin* (1951).
  - Morley (1946), Vaillant (1941), Thompson (1954).
- **The new folders are not yet in `data/lab/sources.json`.** They are recorded in
  `data/corpus/lab/sources/setting/SOURCES.md`. Adding them to the registry
  (`lab.sources`) is a code and config step left to the design work.
- gutenberg.org was down for maintenance on 2026-11-28. The Güegüence was taken from the
  Internet Archive's mirror of Gutenberg 40559.
