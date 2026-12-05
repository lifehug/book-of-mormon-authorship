# Rerunning the Book of Mormon arguments with everything in one place

*Draft, kept current as tests finish. Second write-up, separate from the authorship study. Tests
marked TBD have not been run.*

## Why do this

For almost two hundred years people have argued about the Book of Mormon by pointing at things in
it. This phrase is old English. That name is Hebrew. These place names are towns near Palmyra.
This word switches halfway through. Each argument is a count of something, and almost every one
stops at the count.

A count means little by itself. If a book has 29 place names that look like towns around the Great
Lakes, the question is how many it would have that look like towns around any other lake. If its
grammar matches the 1500s on five features, the question is how many other books printed in the
1820s do the same. Most of these arguments were made by one person with one book and a handful of
comparison texts, because that is what one person could do.

I spent the last few months building something different for the authorship study: about 60,000
English books printed before 1830, hand-typed texts back to 1473, period newspapers, the
manuscripts, Joseph Smith's own writing, a search index over 163 million passages, and language
models that have read nothing written after 1830. That study is finished. All of it is still
sitting here.

So this is the second project. Take the arguments people already make, from every side, and run
each one again with the comparison it never had.

I don't hold a position on where the book came from, and none of these tests can settle that.
What each one can say is narrower: is this feature of the book unusual, and unusual compared with
what?

## The setup: the same four steps for every test

Every test here goes through the same steps, so the results can be read side by side.

1. **State the claim as someone actually made it.** With the source, and with the numbers they
   published. Where I can, I reproduce their number first.
2. **Prove the method on cases where the answer is known.** Before the Book of Mormon is measured,
   the method has to get known cases right. If it cannot find a switch I planted, it has no
   business telling me about a switch in the Book of Mormon. If the check fails, the test stops.
3. **Measure the Book of Mormon and the comparison set the same way.** The comparison set is the
   point. Usually it is hundreds of ordinary books from the library, plus three special groups:
   - books written in Bible style in the 1810s and 1820s (*The Late War*, *The First Book of
     Napoleon* and about two dozen more),
   - real translations of ancient texts into English,
   - Joseph Smith's other dictated texts (the revelations, the Books of Moses and Abraham).
4. **Say what the result does not show.** Every result gets this line.

Three more habits. The rule for what counts as yes and as no is written on a one-page card. Tests about the book's setting score all three candidate worlds together (ancient
America, the Bible's world, the United States of the 1820s), never one alone. And every file that
came from outside is recorded with its address, so anyone can fetch the same thing and rerun it.

### How each test is told

Most of these tests did not work the first time. I would rather show that than hide it, because
the failures say as much about the original arguments as the successes do. So every test below is
told in the order it happened:

1. **The claim**, as the person made it.
2. **Their way first**: their method, and whether I could reproduce their number or check their
   examples. Where I have not bought their book, it says so.
3. **What I tried**: the comparison they did not have.
4. **The check**: the known cases that had to come out right before the Book of Mormon was
   measured.
5. **When it failed: why, and what I changed.** Each wrong turn in order: what went wrong, what
   that told me, what I changed, and why the change still asks the same question. Everything can
   be rerun, so anyone can try the other choices for themselves.
6. **The result**, always next to what it is compared with.
7. **What it means, and what it doesn't.**
8. **What's left.**

## The arguments, side by side

Five groups. "Before" is what the earlier work compared against. "Here" is what this project
compares against.

### 1. Is the language older than Joseph Smith?

| Test | The claim | Who | Before | Here | Status |
| --- | --- | --- | --- | --- | --- |
| BOM-118 | About 64 word uses and phrases had died out of English before the 1740s | Skousen and Carmack 2018 | the Oxford dictionary's last dated citations | each item's claimed sense searched in 207,082 books of 1740 to 1830, with Bible-style books and Joseph Smith's other texts (simulated reading) | **Of 34 items that could be tested, 21 were still in writers' own use in 1740-1830, 2 turn up once, 11 not found; that removes most of the list as evidence of an English out of reach in 1829, not the tight view itself** |
| BOM-119 | The grammar is 1500s English: "did go" past tenses at 20% against under 2% in Bible-style books | Carmack 2015 to 2021 | the King James Bible, Early English Books Online, four Bible-style books | all 207,471 library books of 1500 to 1830, Bible-style books, translations, Joseph Smith's other texts | **Reproduced: a 1500s rate, reached after 1700 by 29 of 179,722 books (mostly reprints, legal charges, hymns) and by nothing else Joseph Smith wrote; one 1822 mock-ancient book (*Chronicles of Eri*, vol. 2) reaches it** |
| BOM-102 | It reads like a translation; it has Hebrew turns of phrase | Tvedtnes 1970, 1991; Parry 2002; Peterson 2002; Skousen 1994 | examples, verse by verse | real translations against Bible-style imitations; other translators of Hebrew; constructions the King James dropped | **Their 170 cited examples check out, but the usual Hebraisms are King James English that imitators match; both translation checks failed (if-and is rare even in literal translations), so this cannot separate a translation from Bible-style writing** |
| BOM-132 | Words like "parents" could not stand in Nephi's Hebrew | a reader of the first paper, 2026 | one word at a time | words the King James Old Testament never uses, against translations, imitations and 300 sermons; "parents" in translators from Hebrew, 1778 to 1876 | **Two directions: the book's vocabulary sits with translations (199 per 10,000, beside Jasher's 184; imitations 456 or more), but it writes "parents" 20 to 2, where translators of Hebrew kept "father and mother" in all but 1 of 397 places** |
| BOM-120 | "Therefore" and "wherefore" switch in the order the book was dictated | Metcalfe 1993 | the book and his revelations | the narrators, 600 long books by one author, 10 English Bibles and 236 translations, on 13 filler-word pairs | **Holds: the habit follows dictation order, not the narrators, and his revelations switch in the same weeks; two sharp switches are rare for authors and translators alike (only in books by more than one hand); this cannot separate "written in 1829" from "translated through Joseph Smith"** |

### 2. Where did the words and ideas come from?

| Test | The claim | Who | Before | Here | Status |
| --- | --- | --- | --- | --- | --- |
| BOM-126 | Phrases come from histories of the Revolution; Abinadi follows Bunyan | Donofrio; Davis 2012 | the named book read beside the passage | every printing ranked among 204,520 volumes on rare phrases and meaning, with Foxe and other widely owned books | **Neither named book stands out: Warren shares no rare phrase; the war chapters' nearest passages are Josephus, and Abinadi's are Foxe's martyrs, not Bunyan's trial; nearness to Josephus fits an 1820s writer and an ancient record alike** |
| BOM-122 | Changes to Isaiah follow Adam Clarke's commentary | Townsend 2025; Jackson's reply | close reading of Clarke's notes, twelve passages | all 552 changes searched in 252,431 books; Clarke's notes against eleven other commentaries (simulated reading) | **Clarke does not stand out: 13 of all 523 changes (2.5%) against 2.0% for the other eleven, 3rd of 12, p = 0.25; against the ancient witnesses, where two models agree the book's changes match the Septuagint and the Dead Sea scroll more than Webster's 1833 revisions do, mostly small changes (number, an added "and")** |
| BOM-124 | New Testament wording appears centuries before Christ | critics since the nineteenth century | single cases | New Testament-only phrases per 10,000 words, against sermons, Bible-style books, Josephus and Sale's Koran; by section and by dictation order | **Large: 195 per 10,000 before Christ, 2.6 times Josephus, 93rd percentile of sermons, nearest Joseph Smith's other texts; it rises at 3 Nephi by about 1.4 times, short of the bar, and with checked quotation chapters the story's calendar fits a little better than dictation order; the shared wording is mostly common vocabulary, not quotation; this cannot separate an 1820s writer from a loose translation** |
| BOM-123 | "Secret combinations" meant Freemasons in 1830 | Vogel 1989; Peterson, Mouritsen and others | examples from each side | every use in 209,467 books and 114,633 newspaper pages to 1830, read for what it names (simulated reading); 19 *Palmyra Freeman* issues of 1829 | **No: 38% of uses in 1827-1830 mean Freemasonry, about half by 1829, not "almost exclusively"; the book's 20 uses read as robber bands, societies or plots; the likeness of the bands to Masonry is not tested** |
| BOM-128 | Its Bible blends ("eat, drink, and be merry, for tomorrow we die") are 1820s idiom | a reader of the first paper, 2026 | one example, a sailor's memoir of 1828 | his pair counted in all 240,307 works, by decade; every blend in the book dated (failed) | **His pair is old: in print from 1654 (the book's spelling from 1695), 41 works, most 1790-1829; dating every blend failed on an uneven library; the chapter's other joins are in no other book; it dates nothing** |
| BOM-129 | "A few stripes" and other New Testament phrases are used in the sense of the 1820s Universalism debate | a reader of the first paper, 2026 | examples | each new sense read in 20 uses of 1640-1779 and 20 of 1780-1829, with *The Late War* and 1650s sermons as decoys (simulated reading) | **No move to the 1820s: the book's new senses are rare in both periods (about 1 use in 16 to 20), -2.1 points late; "few stripes" in the book's sense in 0 of 40 uses; prophecy and a writer's own wording fit alike** |
| BOM-130 | 2 Nephi 28 draws on *Scripture Inquiry* (1828), a Hillsborough sermon (1809) and others | a reader of the first paper, 2026 | the four books read beside the chapter | the four ranked among 204,520 works and 952 Universalism works, with an Alma war chapter as decoy | **None of the four stands out: none shares a rare phrase, and *Scripture Inquiry* is as near an Alma war chapter; the Universalism debate as a whole sits near the chapter, which both readings expect** |
| BOM-131 | 2 Nephi 28 reads Luke 12 the way Henry and Clarke did | a reader of the first paper, 2026 | two commentaries | the 13 commentaries held with notes on Luke 12, against the book's 12 uses (simulated reading) | **Check failed: the commentaries mostly agree and the judge can't tell them apart; reported: 2 yes of 126, Henry 0 of 12, Clarke 0 of 12; at "few stripes" all ten readable notes read graded punishment, a sense the book doesn't use** |
| BOM-135 | 2 Nephi 28 follows the order of argument of Chapin's 1809 farewell sermon: three reasons, then seven "improvements" | a reader on Reddit (r/mormon), 2026 | the two read side by side | ordered outlines (simulated reading), lined up in page order, against 60 sermons and debate pieces of 1780 to 1829 and *Scripture Inquiry* | **No: Chapin lines up with 1 of the chapter's 12 points, 41st of 61, the middle of the group; that removes this sermon as a link, and a chapter following no particular sermon fits both readings** |
| BOM-103 | The book answers the religious debates of 1820s New York | Campbell 1831; Vogel 1993 | a list of twenty topics, read off the book | his twenty topics counted in print from the 1640s to the 1820s; three designs to date a text by its topics | **His list is no mark of the 1820s: print of the 1640s covers 13 of 20, as the 1820s do; only secret societies stand out (7.2 per 100,000 once read); dating by topics failed three checks, so neither reading gains** |

### 3. How was it produced?

| Test | The claim | Who | Before | Here | Status |
| --- | --- | --- | --- | --- | --- |
| BOM-106 | The text carries the marks of speech, not writing | Davis 2020 | examples of oral technique | a speech score from Old Bailey testimony, shorthand trials and sermons, against printed prose and other dictated books | **Reads like speech: 0.88, above all but courtroom testimony (1.09), far above the Bible (0.46) and imitations (0.17); dictated Milton, Scott and James score as writing; fits Davis and a loose translation, less a finished text read out** |
| BOM-127 | Manuscript errors are errors of hearing | Skousen 1998 | an editor's reading, correction by correction | every correction sorted by a written rule, against copied manuscripts and dictated Bible drafts | **One habit, not many: 28 sound-alikes (3.9%) against 0.6% in copies, but 23 are "there" and "their"; it fits any account with the words spoken to the scribe and cannot separate translation from composing aloud; the one manuscript known to be dictated (a Bible draft, 1 in 168) did not show the pattern, so the test is unconfirmed** |
| BOM-125 | It is unlike other dictated or "received" books | Hales 2019; Dunn 2002 | length and schooling | ten language measures on 23 dictated or received books, per 20,000 words | **Not more complex: inside the received books' range on 8 of 10 measures, outside on 2, both plain (1,679 different words in 20,000; the most self-repetition); plot and speed are not tested, and the measures do not choose between the readings** |
| BOM-121 | Its speakers have more distinct voices than a novelist's characters | Fields, Bassist and Roper, about 2021; Larsen, Rencher and Layton 1980 | four novelists (Austen, Cooper, Dickens, Twain) | 354 plays of 1660 to 1700, and random stretches of the book with speakers ignored | **The speakers differ more than one playwright's characters (1.07 against 0.72), but random stretches of the book differ almost as much (0.99); one writer changing kind of writing gives about 1.0, so it cannot tell several hands from one** |
| BOM-107 | It has deliberate chiasmus | Welch 1969; Edwards 2004 | the book and the Bible | the rate in every book | **Done** |

### 4. Does the same hand show up elsewhere?

| Test | The claim | Who | Before | Here | Status |
| --- | --- | --- | --- | --- | --- |
| BOM-104 | The Books of Moses and Abraham share the voice; Rigdon wrote the *Lectures on Faith* | Phipps 1977; Larsen, Rencher and Layton 1980; Reynolds 2005 | Phipps's samples of five men, used by all three | their samples rebuilt and rerun; six measures that had to tell the men apart first | **Phipps and Reynolds reproduce, Larsen does not; one measure just qualified and leans Rigdon for five lectures; it puts the revelations with Smith's letters and Moses nearest the book, which both readings expect** |
| BOM-105, BOM-99 | Smith's revelations and his letters look like two different writers | Holmes 1992; the first study | Smith alone | other writers with two voices (Southcott, Wroe, Trapnel, Snowden, Elias Smith) | **His gap between voices is typical: 0.92 against 0.86 to 1.22 for the other five on common words, and mid-group on both encoders; the small author models swing first to last with the training slice; fits every reading** |
| BOM-100, BOM-101 | A model can be taught to see the person and not the scripture voice | this project | the first study's own scoring and encoders | a scripture-voice reference model (BOM-100); an encoder trained on 45,364 two-register pairs (BOM-101); known two-voice writers | **No gain from either: with the reference, 70.3% against 70.5%; the new encoder met none of its checks, and on 727 known books cross-genre first place stayed 11.8%; voice and person still can't be split** |

### 5. Whose world is it?

| Test | The claim | Who | Before | Here | Status |
| --- | --- | --- | --- | --- | --- |
| BOM-108 | The names are Hebrew, or Egyptian, or invented | Nibley; Tvedtnes, Gee and Roper 2000; Wilcox 2013, 2019 | 124 names against census names, Spalding, Tolkien | letter patterns of King James, Hebrew, Egyptian, Maya, Aztec, classical and census names, and four inventing authors | **The names look like King James names (55% nearest, against 19% for Spalding, Swift and Ossian); that fits a Bible-steeped inventor and Hebrew names spelled the King James way alike; Hebrew and Egyptian could not be compared fairly** |
| BOM-110 | Place names come from towns around the Great Lakes | Holley, 1980s; FAIR's reply | pair by pair | the same spelling rule around 232 regions, control name lists and 1820s gazetteers | **What chance gives: 6 of the book's 57 names match near Palmyra under the strict rule, 9 in a typical region (27th percentile); that removes the map as evidence of local borrowing, without separating the readings** |
| BOM-111 | Its animals, plants and metals do or do not fit ancient America | Coe 1973; Sorenson | item by item | 1,980 things counted against Bible, Mesoamerican, 1820s American and ordinary books; a test of translators' stand-in words | **The book's things are the Bible's (0.50; Mesoamerica 0.17), with no New World things at all, and stand-in words do not close the gap; this compares vocabularies, not what the people had** |
| BOM-109, BOM-112 | 131 details match the ancient Maya | Dale and Dale 2019; Sorenson, Roper, Vogel | one book, coded by the authors | the Dales' 131 items read in six other books; features where the Bible's, Mexico's and the 1820s' worlds disagree (simulated reading) | BOM-112 **the book has 107 of 131, more than any control; the King James histories 88, which fits a people from Jerusalem and a Bible-steeped author alike**; BOM-109 **closed after three designs missed the known-text check (Díaz among the misses); it can't place the book's world** |
| BOM-113 | 174 of 226 claimed anachronisms are now confirmed | Roper 2025 | one coder, no control | each item coded for place and period (simulated reading); five 1800s books set in antiquity as controls | **Holds only loosely: 31% of his confirmed items pass strictly, 85% loosely, and the controls pass loosely as often (Spalding 89%); the tally is not evidence either way** |
| BOM-134 | "If it were ancient, it would have zero anachronisms" | a claim the owner met, 2026 | the book alone | 7 genuine ancient texts in period English, 3 fakes, read the same way (simulated coding) | **Genuine texts are not at zero (0.7 to 22 per 10,000 words; in the story 0 to 9.4); the book, 52, sits among the fakes, above every genuine text; a loose translation and a modern composition both predict that** |
| BOM-136 | The same, with more genuine texts and with books that claim to be older than they are | the owner, 2026 | – | 12 more genuine texts (Babylon, Egypt, India, China) and 6 pseudepigrapha read against their claimed setting (simulated coding) | **Genuine texts stay at 0 to 22 (19 texts); *Enoch*, *Jubilees* and the *Twelve Patriarchs* reach 22 to 34; the book (52) is above all but *Pistis Sophia* (91), so a high score means not from its claimed setting, not modern** |
| BOM-137 | The same, counting only things the story's own people have (not notes, quotations, visions, figures or names) | the owner, 2026 | – | every item coded as an anachronism in BOM-134/136, its use read (simulated judging; check 48/48, kappa 0.88) | **Genuine 0-16 (0-4.4 in the story); pseudepigrapha 1.4-10.7 (their anachronisms are mostly in visions); the book 29, all in the story, above all 19 genuine and all 6 pseudepigrapha, below Eri and Spalding** |
| BOM-114 | The weights in Alma 11 match ancient systems | Welch 1999 | nine parallels with five Near Eastern systems | 20,000 made-up systems as the baseline; round numbers against native Mesoamerican, Bible and 1800s texts | **Alma 11 fits real systems (6 of 8; English measures as well as Roman) no better than made-up ones, by the rule set in advance; its round numbers show no base twenty (40%, against 91% in native texts); a pilot** |
| BOM-115 | Its warfare is ancient, or it is mound-builder forts | Vogel 1986; Ricks and Hamblin 1990 | lists of parallels | war vocabulary against the Bible and Josephus, mound-builder writing, the conquest of Mexico and American wars of 1775 to 1815 | **Not the American wars (0.40); about equally near the Bible (0.66), mound-builder writing and the conquest (0.62); its fortifications cluster tighter than any text, nearest books on American antiquities, which fits Vogel and the Heartland reading** |
| BOM-116 | Its geography fits Mesoamerica, or the Great Lakes | Sorenson; Clark 1989 | maps drawn from the verses | known texts placed on towns, then on real terrain, against random regions; nine invented worlds for consistency | **Not testable yet: no design placed known texts (the Bible fits 58% of the earth), and invented worlds rarely say enough to contradict themselves (3 with a rate, 6 needed); the book's 29 statements show no contradiction, with nothing to compare** |
| BOM-117 | Uto-Aztecan languages carry Hebrew and Egyptian words | Stubbs 2015 | his pairing alone | his sets checked against his own rules and his 2011 vocabulary; his rules on 8 languages that never met; word lists against unrelated and borrowing pairs | **his rules find Hebrew no more than unrelated languages (a Modern Hebrew lead did not survive its rerun); the word-list test rules out a Yaqui-Egyptian layer as big as all his Yaqui sets (161), but is blind at the 49 Egyptian loans he claims for Yaqui, and the other eleven comparisons cannot tell even when checked with real loans** |

## Results so far

### "Therefore" and "wherefore" (BOM-120)

**The claim.** The Book of Mormon presents itself as the work of many ancient writers: Nephi,
Jacob, Mormon, Moroni, and the record of the Jaredites. Writers have habits. One says "therefore",
another "wherefore". In 1993 Brent Metcalfe pointed out that in this book the choice between those
two words does not follow the writers. It follows the order Joseph Smith dictated the book in,
switching once, in the spring of 1829, whoever is speaking. And Joseph Smith's own revelations,
which do not claim to be ancient, switch in the same weeks. Metcalfe read this as one man's habit
changing as he went, which would make the book his. Wunderli (2013) and Eccel (2018) have made the
same argument since.

**The order of dictation.** It is not worked out from these words. Joseph Smith dictated the first
part of the book in 1828, and those 116 pages were lost that June. He started again in April 1829,
with Oliver Cowdery as scribe, and went on from Mosiah through to Moroni. The opening books,
1 Nephi to Words of Mormon (the "small plates"), came last, in June 1829, to stand in for the lost
pages. Historians on both sides accept this order. It rests on the historical record: who was
writing for him and when, the revelation of spring 1829 that tells him not to retranslate the lost
part, the title page filed for copyright on 11 June 1829, and the manuscripts. Here it is taken as
given.

**What each reading expects.**

- *Written in 1829 by Joseph Smith.* One author dictating over about three months. A habit that
  drifts in the order he spoke, and shows up in his revelations of the same weeks, is what you
  would expect.
- *An ancient record, translated.* Even then, the English was produced in 1829, in dictation order,
  through Joseph Smith. On the view that he put the meaning into his own words (often called "loose"
  translation), his English habits would drift in the order he worked, and match his revelations,
  which came through the same person in the same weeks. On the view that the English was given to
  him word for word ("tight" translation), the switch has to be part of the English he was given.
- *Either way*, if the ancient writers' own habits had come through into the English, the words
  would follow the narrators.

So the test can decide one thing outright, narrators or dictation order, and then has to ask
whether a switch like this is normal for a translator, or only for an author.

**Their way first.** Metcalfe counted the two words book by book and printed the counts in page
order and in dictation order. In page order the "wherefore" books sit at both ends, with a
"therefore" stretch between. In dictation order there is one change, partway through Ether, in late
May 1829. He set aside the 42 uses copied from the King James Bible, which are the Bible's wording,
not the dictator's. His book counts come back: in the 1830 edition every book is within two uses of
his figures (his counts match a 1920 edition exactly), and his refined table comes back cell for
cell but one.[[ref:data/lab/reruns/mosiah_priority/metcalfe.json]]

He also counted the revelations: "therefore" only, 29 times, before June 1829; "wherefore" only, 23
times, after. Counted again from the earliest surviving copy, Revelation Book 1, with each
revelation dated by the Joseph Smith Papers: before June 1829, six revelations use "therefore" 11
times and "wherefore" never. From June 1829 to the end of 1830, twenty-six revelations use
"wherefore" 34 times and "therefore" 6. The switch is there, in the same weeks as the book's. It is
not quite "exclusively", and several 1829 revelations he used are not in Revelation Book 1.[[ref:data/lab/reruns/mosiah_priority/revelations.json]]

<!-- fig:bom120 -->

**A second habit.** Metcalfe also printed a pair Arthur Foster noticed in 1983: "whosoever" and
"whoso". Foster's counts come back from the same modern edition. This pair switches too, in
dictation order, a little earlier: in Helaman, among Samuel the Lamanite's chapters. Before the
break "whoso" is 1.6 percent of the two words; after it, 72 percent, and 86 percent once the long
Bible quotations are set aside (the Sermon on the Mount carries the King James "whosoever"). The
change happens inside a single narrator: Mormon's own narration goes from "whosoever" to "whoso" as
it goes from Helaman to his own book. The revelations are too sparse to show it.[[ref:data/lab/reruns/mosiah_priority/whoso.json]]

<!-- fig:bom120b -->

**Narrators or dictation order.** The text was cut into blocks of 2,000 words, and a program found
the single break that best splits them into a "before" rate and an "after" rate. Three explanations
were compared: one break in dictation order, one break in page order, and one rate for each narrator.
First the break-finder had to find breaks planted in library books joined end to end, in 90 percent
of pairs. It found 186 of 200 (93 percent), once each book's own blocks were shuffled; without that,
three of the few books that lean to "wherefore" contributed real switches of their own and hid the
planted one.

One break explains the book. Before it, "wherefore" is 2 percent of the two words; after it, 88
percent. Dictation order beats the narrators (485 against 529 on the fit score, lower is better, a
gap of 10 deciding) and page order (902). The plainest evidence is inside single narrators. Ether's
first chapter has "therefore" 13 times and "wherefore" 7; its later chapters 11 and 55. Words of
Mormon, in Mormon's voice but dictated last, has "wherefore" 5 times and "therefore" not at all.[[ref:data/lab/reruns/mosiah_priority/result.json]]

**Is a switch like this normal?** For authors, no. Of 264 long single-author books in the library
that use the two words at least 100 times, none switches as sharply and as strongly. The nearest,
a collection of Thomas Paine's political writings (1819), is weaker on both counts. For
translators, also no. Ten English Bibles were read the same way, nine of them by single translators
(Charles Thomson 1808, Robert Young 1862, Julia Smith 1876, Isaac Leeser 1853 and others), along
with 83 long works the library's catalogue marks as translations. None comes close. The two real
shifts that turned up follow something else. Julia Smith's Bible changes near the turn from the Old
Testament to the New, where her source language changes. The King James Bible's habit follows the
six companies of translators who divided the books among them, not the order of the books and not
the original authors.[[ref:data/lab/reruns/mosiah_priority/translators.json]]

<!-- fig:bom120c -->

**Not just these two words.** "Therefore" and "wherefore" are filler words, and so are "whoso" and
"whosoever". A fair test should not pick the two pairs that happen to switch in this book and ask
only about those. So the same check ran on a fixed list of thirteen interchangeable filler pairs,
chosen before anything was counted: "therefore/wherefore", "whosoever/whoso", "while/whilst",
"among/amongst", "toward/towards", "said unto/said to", "hath/has", "doth/does", "ye/you",
"upon/on", "afterward/afterwards", "spake/spoke", "saith/says". Every text was read the same way:
the book, the ten Bibles, 236 library translations, and 600 long books by single authors. A pair
counts as switching sharply if it changes at least as sharply as the book's "whoso" switch.

In the book, eleven of the thirteen are used often enough to read, and only the two already known
switch sharply. The others stay level or drift a little. Among other texts, two sharp switches are
rare: 2 of 600 single-author books, 2 of 236 translations, none of the Bibles. And each of those
four is a volume put together by more than one hand: Rabelais by two translators, with the break
where one hands over to the other; Böhme's works by several; Burnet's *Theory of the Earth*, whose
halves came out separately; Hooker's works bound with Walton's life of him. Translators' habits do
drift, sometimes several at once at a pause in the work, but gently.[[ref:data/lab/reruns/mosiah_priority/fillers.json]]

<!-- fig:bom120d -->

**What it means, and what it doesn't.** The habit changes in the order the book was dictated, not by
the writers it names, and two separate word habits do it at two points in the spring of 1829. That
rules out the ancient narrators' own habits showing through into the English. Checked on thirteen
filler pairs, not just the two that switch, the book is still rare: two sharp switches turn up
otherwise only in books made by more than one hand. It does not decide between the two readings. Both expect a switch in dictation order, because on both the English came
through Joseph Smith in that order, and his revelations switch with it. And a switch this sharp is
rare for authors and for translators alike, so neither comparison makes it ordinary for one reading
and odd for the other. The translations could not settle it fully, because every full Bible took
years and none recorded the order its translator worked in. The comparison that would settle it is a
long translation dictated in weeks with a documented order of work, beside a long original dictated
the same way.


### Claimed sources, ranked (BOM-126)

**The claim.** Two claims name a specific nineteenth-century book behind part of the Book of
Mormon.

Thomas Donofrio says the war chapters (Alma 43 to 62) borrow their wording from histories of the
American Revolution, above all Mercy Otis Warren's *History of the Rise, Progress and Termination
of the American Revolution* (1805) and David Ramsay's histories. He points to shared phrases
such as "the cause of liberty". His lists are set out in full in his essay "Early American
Influences on the Book of Mormon" on the MormonThink site.

William Davis, in "Hiding in Plain Sight" (*Los Angeles Review of Books*, 2012), says the story of
Abinadi before King Noah (Mosiah 11 to 17) follows the trial of Faithful at Vanity Fair in
Bunyan's *The Pilgrim's Progress* (1678) point by point. He lists fourteen shared elements: both
men are seized, examined before an assembly, called mad, accused of slandering the rulers; both
speak boldly, are condemned and burned, seal their testimony with their death, and win over a
witness (Hopeful in Bunyan, Alma in the Book of Mormon).

**The logic.** Both arguments run the same way. Lay two books side by side, list what they share,
and infer that one writer had the other book open, or in memory. If that is right, the Book of
Mormon was written by someone who had read these books, and in the 1820s they were common in
American homes. The standard reply is that two long books on similar subjects always share
something: phrases about liberty in any war story, an arrest and a trial in any martyr story. A
list of parallels cannot tell those two apart. What tells them apart is a comparison: is the named
book closer to the Book of Mormon than other books of its kind?

**What each reading expects.** If the war chapters or the Abinadi story were composed in the 1820s
by someone working from these books, the named books should stand out from the library: near the
top in shared phrasing, or with their passages among the nearest to the passages in question. A
nineteenth-century origin does not need these particular books, though. The book could have been
written in the 1820s from other reading, and then these two claims would fail while the wider
reading stands.

Readers who take the book as an ancient record translated have no reason to expect Warren, Ramsay
or Bunyan to stand out. On a "tight" view of the translation, in which the English wording itself
was given, any parallels are chance. On a "loose" view, in which Joseph Smith put what he saw into
his own words, his English could carry phrases from books he knew. A few shared phrases would then
fit either reading. A whole scene laid out in the order of Bunyan's would be harder to fit.

**Their way first.** Both claims were made by reading, not counting, and both can be rerun their
own way. Davis numbers his fourteen elements, so each can be looked for in the Abinadi story, in
Faithful's trial, and in other martyr stories. Donofrio sets out each phrase with its page and
verse, so each can be scored by how rare it is in the library. Both are done below, after the
claim behind both lists: that the named book is an unusually close neighbour.

**What I did.** The first study already has a fair way to ask that question. It scored every
volume in a library of about 200,000 volumes printed from the 1780s to 1830 against the Book of
Mormon, on two measures:

- **Shared rare phrases:** how many phrases the volume shares with the Book of Mormon that are
  rare in the library as a whole, for its length. Common phrases ("the cause of liberty") count
  for little. This is the measure on which *The Late War* (1816), a borrowing candidate others have
  proposed, ranked 131st.
- **Closeness in meaning:** a model that reads for sense rather than wording found, for each
  passage of the Book of Mormon, the hundred nearest passages anywhere in the library. Of 221,373
  volumes, 30,994 hold at least one such passage, and those are ranked.

So I looked up each named book, every printing the library holds, and took its best-placed copy.
Then I went down to the passages that matter: for the war chapters and for the Abinadi story,
which works fill the nearest places, and where do the named books' own passages fall? For the
Abinadi story I also found the trial of Faithful itself in 21 printings of Bunyan, so the scene
could be scored on its own.

I added comparisons. Foxe's *Book of Martyrs* is the most widely read collection of martyr stories
in English, and the natural test for a claim about a martyr's trial: if Abinadi follows Faithful,
he should follow Faithful more closely than he follows Foxe. *Paradise Lost*, the Westminster
Confession and the Apocrypha were scored as other widely owned books. *The Late War* and *The
First Book of Napoleon*, both proposed elsewhere as borrowing sources, give the scale.

**The check.** Before any of this was looked up for the Book of Mormon, the method had to pass
three tests with known answers. First, with *The Late War* itself as the target, its own other
printings should come out at the top of the library. Second, the study's published ranks had to
come back exactly. Third, given the trial of Faithful from one printing of Bunyan, the passage
search had to find the same scene in other printings.

The first test failed at first, and the failure was in the list, not the ranking. The list of
"other printings" had been taken from the study's list of volumes excluded from the phrase
counts, and that list holds every history of the War of 1812, not only Hunt's book. The nine
volumes that really are *The Late War* came out at ranks 1 to 9; the rest of that list was
scattered far down. So the definition of "another printing" was narrowed to the author Hunt with
"late war" in the title, and the bar was kept the same. This also gave a useful fact for scale:
the best-placed *other* history of the same war ranked 66th. A book on the same subject does not
rank like a reprint.

With that fixed, all three tests passed. Hunt's nine printings ranked 1 to 9 of 204,527 volumes.
The study's published ranks came back exactly: 131 for *The Late War*, 63 for *Napoleon*, 9,496
for *View of the Hebrews*, and all 139 of the entries checked from Rick Grunder's *Mormon
Parallels*. And Faithful's trial in one printing found itself in another in 59 of 60 tries.

**The result.**[[ref:data/lab/reruns/claimed_sources/result.json]]

<!-- fig:bom126_ranks -->

| Book | Shared rare phrases: rank of 204,520 | Closeness in meaning: rank of 30,994 |
| --- | --- | --- |
| Warren, *History of the Revolution* | none shared | no near passage |
| Ramsay, *History of the American Revolution* | none shared | 24,650 |
| Ramsay, *History of the Revolution of South Carolina* | 26,999 | 16,079 |
| Ramsay, *Life of Washington* | none shared | no near passage |
| Ramsay, other histories | 13,276 | 8,878 |
| Bunyan, *The Pilgrim's Progress* | 1,073 | 511 |
| Foxe, *Book of Martyrs* | 4,756 | 44 |
| Milton, *Paradise Lost* | 6,034 | 816 |
| Westminster Confession | 10,693 | 1,755 |
| The Apocrypha | none shared | no near passage |
| *The Late War*, for scale | 131 | 17,678 |
| *The First Book of Napoleon*, for scale | 63 | 4,706 |

Each rank is the best of any printing the library holds. "None shared" means not one rare phrase
in common.

The histories of the Revolution are in the crowd on both measures. Warren shares no rare phrase
with the Book of Mormon and has no passage among the nearest hundred to any passage of it.
Ramsay's best showing, among his histories of South Carolina and the United States, is 13,276th on
phrases.

Going down to the war chapters makes the same point more sharply. Their 236 passages have 23,515
nearest places between them. The fifteen works that fill the most are all editions of Josephus,
the first-century Jewish historian of the war with Rome, widely reprinted in America. Those
fifteen editions hold 2,033 places. Every printing of Warren together holds none; every printing
of Ramsay together holds 8.

<!-- fig:bom126_passages -->

Bunyan is more interesting, though not in the way Davis argued. On phrases, his best rank (1,073)
rests on just three shared rare phrases in a short 1787 printing; his typical printing ranks
44,721st. On meaning he ranks 511th, which is high, and his passages turn up near the war chapters
about twelve times as often as their number would predict. But the scene the claim is about is
not close. The trial of Faithful is not among the hundred nearest passages to any part of the
Abinadi story. For every one of the 44 Abinadi passages, Foxe's martyrs have a nearer passage. The
single works that fill most of the nearest places to Abinadi are, again, editions of Josephus; by
kind of book, sermons and devotional writing fill nearly half of them (2,026 of 4,314). One caution on Bunyan's good meaning rank: the program judges whether a book
stands out by comparing it with books of the same kind and length, and for Bunyan that is fiction,
not religious writing, so his rank looks stronger than it is.

**Davis's fourteen, element by element.** Davis's own sentence is a strong one: "no other
narrative follows Bunyan's variation of the story in all of these fourteen elements as closely as
Smith's account of Abinadi." Martyr stories are many, so that can be checked. I took his fourteen
elements as he numbers them: bound and thrown into prison; a leader assembles a group to examine
him; brought before the leaders and tried; accused of being mad, of stirring up contention, of
slandering the leaders; speaks boldly; condemned to death; scourged; burned; seals his testimony
with his blood; converts a witness who becomes a main character; other converts follow and leave
the city; they enter into a covenant.

Each was looked for in Abinadi's story (Mosiah 11 to 18), in Faithful's trial (Bunyan's first
edition, 1678, from Vanity Fair to Hopeful joining Christian), in Stephen's (Acts 6 to 9, the
story Davis says Bunyan reworked), and in 30 martyr narratives drawn at random from an American
edition of Foxe's *Book of Martyrs*. One model read each story with the list (simulated judging by
an AI model); a second model, blind to the first, did the same. They agreed on 97 percent of the
476 story-and-element pairs (kappa 0.93).[[ref:data/lab/reruns/claimed_sources/davis.json]]

The check passed first: Faithful 13 of 14, Abinadi all 14, and a war chapter of Alma none.

| Story | Elements shared with Abinadi, first model | Elements shared with Abinadi, second model |
| --- | --- | --- |
| Faithful's trial, Bunyan | 13 | 13 |
| Stephen, Acts 6 to 9 | 3 | 2 |
| Foxe, best of 30 | 7 | 9 |
| Foxe, middle of 30 | 5 | 5 |
| Foxe, fewest of 30 | 0 | 0 |

<!-- fig:bom126_elements -->

On Davis's own terms, his sentence holds in this sample. No Foxe narrative comes near (three of
the thirty share none, by the first model): the best
share 7 of the fourteen with Faithful (9 by the second model), where Abinadi shares 13. The Foxe
stories have the arrest, the trial, the bold defence, the sentence and the fire. What they lack
are Davis's middle and last elements: none of the 30 has the martyr accused of stirring up
contention or of slandering the rulers, only 2 have a scourging, one has a witness converted who
then carries the story, and none has converts leaving the city or entering into a covenant.
Stephen's story, Bunyan's base, shares only three.

There is a catch built into this count, and it should be plain. Davis drew the fourteen from these
two stories. Any two stories, compared by a list made from what they share, will share all of it.
So the count shows that the Abinadi-Faithful pairing is unusual among martyr stories on the
features Davis picked, which is his claim. It cannot show how unusual such a pairing would be if
one went looking for it among many stories, which is how it was found.

**The story-order comparison.** The study has a measure built for this: it has a model list the
events of each story in order, names replaced by roles, and lines two lists up, counting a match
only when two events mean the same thing by a fixed threshold, then asks whether the matched
events come in the same order more often than chance. I ran it as the study did, Abinadi against
Faithful, Stephen and the 30 Foxe narratives.[[ref:data/lab/reruns/claimed_sources/davis.json]]

It finds nothing. Abinadi's story gives 48 events and Faithful's 24, and not one pair reaches the
threshold. Faithful comes 21st of 32, tied with 11 others at zero. No story, Foxe or Stephen, lines
up more than two events with Abinadi's, and none comes near the order test's bar. At the grain
of single events in plain words, Abinadi before Noah and Faithful at Vanity Fair do not read as
the same story.

**Donofrio's lists, phrase by phrase.**

Donofrio's essay sets out 456 pairs: a phrase from Warren, Ramsay, Washington's letters and
other writers of the founding era, and beside it a Book of Mormon phrase with its verse. I parsed
every pair and looked for every phrase of two words or more in each of 195,062 library works
printed from 1780 to 1829. The check came first: the scan had to find Donofrio's own Warren and
Ramsay wording in a held copy of that author for at least 8 items in 10. It found 109 of 120 for
Warren and 102 of 106 for Ramsay.[[ref:data/lab/reruns/claimed_sources/donofrio.json]]

Most of the phrases are everywhere. Of the 546 Book of Mormon phrases listed and scanned, 213 are in more than
a thousand works and 67 more in over a hundred. "The cause of liberty" is in 10,746 works; "a free
government" in 8,225; "the blessings of liberty" in 2,789. Only 15 listings, 10 different phrases, are rare by
the study's rule (in five works or fewer). Another 190 are in no work at all, and these are telling: they are the Book
of Mormon's own wording where it differs from the history beside it ("to conquer in this place or
die" against Warren's "to conquer or die"; "thousands did flock unto his standard" against
"multitudes flocked to the American standard").

| Donofrio's pair | Warren or Ramsay | Book of Mormon | Works holding the Book of Mormon wording |
| --- | --- | --- | --- |
| Warren p. 24 / Alma 51:17 | the cause of liberty | the cause of liberty | 10,746 |
| Ramsay p. 85 / Alma 46:13 | the blessings of liberty | the blessings of liberty | 2,789 |
| Warren p. 109 / Alma 14:6 | a consciousness of their own guilt | a consciousness of his own guilt | 7 |
| Warren p. 202 / Alma 56:17 | to conquer or die | to conquer in this place or die | 0 |

Then the question that matters: which of the rare phrases are actually in Warren or Ramsay? None.
The 10 rare Book of Mormon phrases turn up in Thomas Chalkley's journal, a Peninsular War
narrative, Hannah Adams's history of New England, sermons and magazines, never in a copy of Warren
or Ramsay. Of the list phrases that a held copy of Warren does share word for word with the Book of
Mormon, 51 of 65 are in over a thousand works; for Ramsay, 64 of 71. (This last count was added
after the scan, to say which shared phrases are the authors' own; it was not on the card.)

Donofrio's own lists also fail to single out his books. Warren's best copy holds 38 of the 149
Book of Mormon phrases on his Warren list; nine other works hold more, among them histories of
England and of America. Ramsay's best copy holds 54 of his 134, first, but a history of Great
Britain holds 53 and the *London Chronicle* 49. Any long history of a war in that period shares
most of these phrases.

**What it means, and what it doesn't.** For the war chapters, the nearest books in print are not
histories of the American Revolution but Josephus. For the Abinadi story, the nearest are not
Bunyan's trial scene but martyr stories in general, Foxe above all, with Josephus and sermons
filling more of the nearest places still. Both claims, as made, single out a book that the library
does not single out, and Donofrio's own phrase list, scored, says the same: its shared phrases are the common wording of the age.

That is a result about these two claims, not about where the book came from. It fits a book
written in the 1820s by someone steeped in the Bible, Josephus and martyr literature rather than
in Warren or Bunyan. It fits as well a translation of an ancient record whose wars and trials
resemble ancient wars and trials, as Josephus's do. Nearness to Josephus does not separate those.
Nor does this rule out a handful of borrowed sentences, which whole-book and passage ranks would
not see.

Davis's elements make a different point from the searches, and the two should be kept apart. On
the fourteen features he picked from the two stories, Abinadi and Faithful match as no Foxe martyr
does. On wording, on passage meaning and on the sequence of events read blind, Bunyan's trial
scene is not close. Readers who see a borrowed outline will point to the first; readers who see a
common story of arrest, trial and fire told twice will point to the second, and to the fact that
the list was drawn from the pair. Neither reading of the book's origin is settled by it: an
outline like this fits an 1820s writer who knew Bunyan, and on the believing reading the shared
features are ones a prophet-martyr story tends to have, from Jeremiah to Stephen, though Stephen's
own story shares only three of them.

### Numbers, and the weights in Alma 11 (BOM-114)

**The claim.** Two questions about the book's numbers sit together here.

The first has no published claimant that I found. Many defenders of the book place its story in
ancient Mesoamerica, and the Maya and the Aztecs counted in twenties, not tens. Their round numbers
were 20, 40, 400, where ours are 10, 50, 100. Does the Book of Mormon count that way?

The second is John Welch's, from 1999 ("Weighing and Measuring in the Worlds of the Book of
Mormon"). Alma 11 sets out a system of weights and money. A senine of gold, a seon worth two
senines, a shum worth two seons, a limnah worth all of them together. Silver has the same steps
(senum, amnor, ezrom, onti), with smaller pieces below: a shiblon worth half a senum, a shiblum
half of that, a leah half again. An antion of gold is worth three shiblons. Welch laid its features
beside five Old World systems: the laws of Eshnunna (with a Hittite rate beside them), the Greek
ways of saying fractions, the Hebrew shekel and its pieces, the Egyptian grain measure and its
fractions, and an Egyptian weight. He read the match as a sign of ancient roots.

**What each reading expects.** On the twenties, believing readings differ. A reader who sets the
book in Mesoamerica might expect some base-twenty counting to show, because the value of a number
survives translation: 400 stays 400 whatever words carry it. Another believing reading expects none,
since the book presents the Nephites as a people from Jerusalem who kept their fathers' language
and records. Readers who date the book to the 1820s expect ordinary English habits, round numbers
in tens and hundreds.

On Alma 11, Welch's reading expects the system to fit ancient Near Eastern ones better than chance,
and better than the systems an American of the 1820s used. The 1820s reading expects a made-up
system, which would fit a real one only as often as any invented system does, and would share most
with the measures its writer knew. That is the comparison nobody had made: how often does a
made-up system match real ones as well as Alma 11 does, and do the features Welch lists also turn
up in English and American measures?

**Their way first.** For the twenties there is nothing to reproduce. For Alma 11 I read Welch's
article, as printed in the *Journal of Book of Mormon Studies* (1999), and listed every parallel
he draws. I count nine of number and function, and three of
names. The table checks Alma's side of each in the 1830 text, and then asks the question Welch did
not: which other systems share it? The systems are a list of 21, each cited to a source we hold
(below).[[ref:data/lab/setting/numbers/result_round2.json]]

| Welch's parallel | His system | In the 1830 text | Ancient Old World systems sharing it (of 14) | British and American systems sharing it (of 6) |
| --- | --- | --- | --- | --- |
| A senum of silver equal to a measure of barley | Eshnunna, Hittite | yes | not a feature of a list of values | not a feature of a list of values |
| The metal buys "every kind of grain" | Eshnunna | yes | not a feature of a list of values | not a feature of a list of values |
| A set daily wage (a judge's senine a day) | Eshnunna | yes | not a feature of a list of values | not a feature of a list of values |
| One and a half said as "three halves" (the antion) | Egyptian, Greek | yes | 1 | 0 |
| Pieces worth a half and an eighth of the main unit | Hebrew | yes | 4 | 2 |
| Each step a doubling or a halving | Egyptian grain measure | yes | 2 | 2 |
| Six measures in that run of doublings | Egyptian grain measure | yes | 1 | 1 |
| A whole worth the sum of lesser pieces (the limnah) | Egyptian grain measure | yes | 1 | 1 |
| The relative steps match exactly | Egyptian weight (Smith's table) | yes | 6 of 8 values with the grain fractions | not compared |

Alma's side of all nine is in the 1830 text. The number features are not peculiar to the ancient
Near East. A run of doublings, pieces worth a half and an eighth, six steps in the run, a large
piece worth the sum of smaller ones: each is in at most four of the 14 ancient systems, and in one
or two of the six British and American ones, English corn measure and avoirdupois weight among
them.
The Roman as, with its twelfths, is the only system on the list that has a piece worth one and a
half of another. Three parallels (barley, grain, a daily wage) are about how the money was used,
not its numbers, and cannot be checked on a list of values. Welch's three name parallels are a
question about names and are not tested here.

**What I tried.** For the twenties: take every round number between 20 and 400 in a text and ask
what share are also multiples of twenty. Then compare the Book of Mormon with native Mesoamerican
texts in English, the King James Bible and Josephus, and English books of the 1800s to 1830. I
also tried something broader: place the book by its whole number profile, its favourite numbers
(7, 12 and 40 in the Bible; 13, 20 and 52 in Mesoamerica), how it counts years, how it writes
numbers.

For Alma 11: write its values as ratios of the senine (1/8, 1/4, 1/2, 1, 1 1/2, 2, 4 and 7), score
the fit to each real system of weights, coins or measures on one rule (values shared, divided by
values in either), and then do the same for 20,000 made-up systems to see how often chance does as
well. The first list of real systems was compiled from memory. It has been replaced by a list in
which every system is cited and every value is checked against the source by a program: the 1911
*Encyclopaedia Britannica* on weights and measures for most of the ancient systems, Smith's
*Dictionary of Greek and Roman Antiquities* (1875) for Roman coins, the Coinage Act of 1792 for
American coins, Kelly's *Universal Cambist* (London, 1821) for English measure, troy weight,
sterling and Spanish money, Clavigero (1787) for Aztec counts of cacao, and Welch's own article
for the Egyptian grain fractions and the Hebrew half and eighth shekel. Seven systems on the first
list had no source in hand and were dropped.

**The check.** One for each idea. For the twenties: the native texts had to come out clearly above
the Bible and the modern books, or the measure cannot see base twenty through an English
translation at all. For the whole profile: hold each known text out in turn and see whether the
method puts it back in its own tradition, 75 percent of the time overall and at least half in each
tradition.

**When it failed, and the second try.** The twenties check passed. The profile check did not, at
first: 71 percent against a bar of 75, and only 3 of 7 Mesoamerican pieces went home. The
Mesoamerican side was too small, 694 numbers in four texts, and one of them (a 1908 summary of the
Popol Vuh) sorted with modern writing. The decoy said something worse. *The Late War*, a book of
1816 written in Bible style, landed with the Bible in 7 of its 8 parts. The profile was reading
Bible style, not counting.

The second try changed only the Mesoamerican side. Two held translations were added: Allen
Christenson's *Popol Vuh* (2007, his translation only, without his notes) and Ralph Roys's
*Chilam Balam of Chumayel* (1933). That doubled the native numbers. Everything else stayed as it was.
Now the check passed: 79 percent overall, with 11 of 16 Mesoamerican pieces going home (69
percent), the Bible and Josephus 82, modern books 86.[[ref:data/lab/setting/numbers/result_round2.json]]
Roys's Chumayel went home in all 5 of its parts. Christenson went home in 2 of 4. *The Late War*
still landed with the Bible in 7 of 8.

**The result: twenties.**[[ref:data/lab/setting/numbers/result.json]]

<!-- fig:bom114_twenty -->

The habit survives translation. The native texts show it plainly: 32 of 35 round numbers are
multiples of twenty, 91 percent. Clavigero's *History of Mexico*, written by a Jesuit
born in Veracruz and read here in its 1787 English translation, carries some of it, 66 percent. Modern English books sit at 60 percent and the Bible and
Josephus at 53. The Book of Mormon shows none of it: 19 of 47, 40 percent, below both the Bible
and ordinary English books. These are small counts, 35 numbers on one side and 47 on the other,
and much of the native figure comes from the translators writing time in scores ("four score
years"). With Christenson and Roys added, the native share is 45 of 51, 88
percent.[[ref:data/lab/setting/numbers/result_round2.json]]

**The result: the whole profile.** With the check passed, the book was placed. Five of its 7
parts sit with the Bible and Josephus, one with Mesoamerica and one with modern books, so by the
rule set beforehand (two parts in three) it sits with the Bible. Without the chapters it quotes
from the Bible, 5 of 6. On the eight counting measures alone (how round its numbers are, which
numbers it favours) it is mixed: 4 parts modern and 3 Bible.[[ref:data/lab/setting/numbers/result_round2.json]]

| Text | Parts with the Bible and Josephus | With Mesoamerica | With modern books |
| --- | --- | --- | --- |
| Book of Mormon | 5 | 1 | 1 |
| *The Late War* (1816), held out | 7 | 0 | 1 |
| Roys's *Chumayel*, held out | 0 | 5 | 0 |

The book sits where *The Late War* sits. So the placement says what the decoy says: the profile
picks up a Bible-style way of writing numbers ("the thirty and fourth year", "threescore and ten"),
which a translation in King James style and an 1820s book in that style would both have.

**The result: Alma 11.** Against the cited list, the best fit is the system Welch pointed to: the
Egyptian grain fractions, a heqat and its halves down to a sixty-fourth, share 6 of Alma's 8 values
in a system of 7 (score 0.67). Next come English corn and wine measure (5 of 8 in a system of 7)
and Roman coins (4 of 8 in a system of 4), both at 0.5. Avoirdupois weights share 7 of the 8,
the 7 included (the seven-pound weight), but spread over 17 pieces. The best Mesoamerican fit,
Aztec counts of cacao beans, shares 2.[[ref:data/lab/setting/numbers/result_round2.json]]

<!-- fig:bom114_alma_cited -->

| System | Setting | Values shared with Alma 11 | Pieces in the system | Score |
| --- | --- | --- | --- | --- |
| Egyptian grain fractions | ancient Old World | 6 | 7 | 0.67 |
| English corn and wine measure (1821) | Britain and America | 5 | 7 | 0.50 |
| Roman coins | ancient Old World | 4 | 4 | 0.50 |
| Avoirdupois weights | Britain and America | 7 | 17 | 0.39 |
| Hebrew shekel pieces | ancient Old World | 3 | 3 | 0.38 |
| Aztec cacao counts | Mesoamerica | 2 | 4 | 0.20 |

Under the rule fixed in advance, made-up systems built from the kinds of steps real systems use,
597 of 20,000 fit some cited system as well as Alma 11 does: 3.0 percent, under the bar of 5
percent. So on the cited list Alma 11 fits better than a made-up system. Under the second rule,
made-up systems built from any small ratios, none of 20,000 does.[[ref:data/lab/setting/numbers/result_round2.json]]

That reverses the first, uncited run, where 10 percent did as well. The change comes from which
pieces each system lists. With its sourced values the Egyptian grain measure is the heqat and its
fractions alone, a near copy of Alma's run of halvings, and English measure lost its half pint.
On the first list, the Egyptian measure also carried two large units, and the fit was weaker. A
verdict that turns on which pieces of a system are listed is a thin one.

**What it means, and what it doesn't.** The book's round numbers do not lean to twenties. That is a
fact about its counting in English, on small counts. It is what the 1820s reading expects and what
a believing reading with Nephites keeping an Old World reckoning expects. It sits less easily with
the idea that a Mesoamerican way of counting would show through the translation, as it does in
Clavigero. It cannot rule that idea out: 47 numbers is few, and a people need not take up their
neighbours' counting. Its whole number profile sits with the Bible, as *The Late War*'s does, so it
measures the book's King James style, which every reading expects.

On Alma 11, the ratios now fit Welch's Egyptian grain fractions better than 97 percent of made-up
systems do. That is what Welch's reading expects. The second-best fit is the English measure of the
1820s, and every number feature Welch names is also in British weights or measures. So the fit
points to the shape all these systems share, a run of halvings, more than to one place: a writer
who knew pints, quarts and gallons, and a people who kept an Egyptian-style reckoning, would both
produce it. The test does not touch his name parallels.

**Smith's table.** Welch's text says the match with Egyptian weights "is developed further on
table 6", but the printed article has only tables 1 to 5. What it gives instead, on page 42, is
Robert Smith's pairing: the Nephite leah as the Egyptian *kite* weight of about 0.31 ounces, and the
gold limnah as the "light" mina of about 17.6 ounces. In Alma 11 the limnah is worth seven senines
and the leah an eighth of a senum, so a limnah is 56 leahs. The two weights Smith names give 17.6 ÷
0.31 = 56.8. So the arithmetic holds to about one percent. That fits Smith's pairing. It is also a
single ratio chosen from many possible pairs of ancient weights, so it does not stand as a test on
its own.

### The names (BOM-108)

**The claim.** The Book of Mormon has 163 names that are not in the Bible: Nephi, Moroni,
Zarahemla, Coriantumr. On one side they are read as Hebrew or Egyptian, name by name. Hugh Nibley
paired Paanchi and Korihor with Egyptian names. John Tvedtnes, John Gee and Matthew Roper in 2000
found 16 of the book's names in ancient Hebrew inscriptions. Black and Wilcox in 2011
argued the names break the habits fiction writers follow. And Wilcox and colleagues, in 2013 and
2019, compared the sounds of 124 names with 100 census names, Solomon Spalding's invented names and
Tolkien's, and found the book's names patterned like real names rather than one author's
inventions. On the other side, the names are read as made up.

**Why it matters.** A name is a small, hard-to-fake piece of a language. If a writer in the 1820s
invented 163 names, they should carry his habits: the sounds and spellings of the names he knew.
If they came from Hebrew, Egyptian or an older language, they should carry the habits of those
languages, at least as far as English spelling lets them through. Either way the names should look
like something. The question is what.

**What each reading expects.** Latter-day Saints read the names as ancient names, brought into
English with the rest of the book. On the "tight" view of translation (some witnesses said Joseph Smith
spelled unfamiliar names out letter by letter, so the spellings would be as given); on a looser view
he spelled them as an English speaker would. Either way, a Hebrew name brought into English in the
1820s would most naturally be spelled the way the King James Bible spells Hebrew names. Readers who
date the book to the 1820s expect invented names, and a man steeped in the King James Bible would
invent names that look like its names.

So both readings predict names that look like King James names. That is the difficulty this test
runs into, and it is why the result needs care.

**Their way first.** Wilcox's study cannot be rerun as it was. It needs a hand transcription of
every name into sounds and a particular online calculator, and the data were not released. So I
built a rough stand-in with letters instead of sounds, labelled as a stand-in. It points the same
way: the book's names sit closer to names from the 1790 census than to Spalding's.

For Tvedtnes, Gee and Roper, names were reduced to a skeleton of consonants. All 7 of their 16 names
that could be tested this way match a Hebrew inscription name. But the same rule matches 26 percent
of all the book's names, 27 percent of King James names, and 20 percent of the book's names with
their letters shuffled. Their matches come back, and so do matches for almost anything.

**What I added.** Lists to compare with: 4,673 King James names, 752 Hebrew names from inscriptions,
8,451 Egyptian names, 2,774 Native American treaty signers, Maya rulers, Aztec names, classical names
as printed in English, the 1790 census, and names four authors invented (Spalding, Jonathan Swift,
Edmund Spenser, and James Macpherson's *Ossian*). For each list, a simple model of its letter
patterns. Then the question: which list does each Book of Mormon name look most like? Invented names
scored the same way are the comparison the earlier work lacked at this size.

Then two more steps. First, sounds instead of letters. Every list was rewritten in one set of 26
sounds, by rules that follow each list's own convention: English spelling read as an English reader
would say it, Hebrew and Akkadian as scholars transliterate them, Egyptian the way Egyptologists say
their consonant-only spellings aloud, Nahuatl in Spanish colonial spelling, Maya in the epigraphers'
alphabet. "Joshua" becomes *joxua*, the inscription name Ḥašab-Yahū becomes *haxabyahu*, the
Egyptian ꜥnḫ becomes *anez*. The rules are in the code and anyone can change them. This is Wilcox's
idea, sounds rather than spellings, rebuilt with open tools.

Second, a fairer invention baseline. Swift and Spenser did not write scripture. The better
comparison is the people who wrote in Bible style in the 1810s and 1820s, the Book of Mormon's
nearest neighbours. Seven such books are held, and the same rule pulled every name from each.

**The check.** Two. Names held out of each list had to be sorted back into their own list well
above chance. And a spelling check, which turned out to decide what the test can say. King James
names were rewritten the way scholars transcribe Hebrew. If the method sorts by language, they
should still go to the King James list.

The sound version had one more check before those two. The English rules were set against the
Carnegie Mellon pronouncing dictionary, which is open and gives how many names are said. For the
690 King James names it holds, the rules gave the same consonants 93 percent of the time; for 717
census first names, 94 percent. The bar was 75.[[ref:data/lab/names/sounds.json]] Where they
differ it is mostly Greek and Latin names said the modern way: "Caesar" as *seezer*, "Cornelius"
with a *y*.

**When it failed, and what changed.** The held-out check missed twice on the English-spelled lists
before it passed. First (49 percent against a bar of 50), census given names kept going to King
James names and to census surnames. That is fair: a given name in 1790 was very often a Bible name,
and a surname is often a given name. The two census lists were merged. Second (58 percent against
60), every list had been cut to 120 names to fit two tiny lists that are not part of this
comparison; the English lists were allowed 600. The third run passed, at 68 percent.

The spelling check failed every time, and that failure sets the limit. Only 8 percent of the King
James names in scholarly dress were still recognised as King James names; 47 percent went to the
Hebrew-inscription list. A letter model like this sorts names mostly by how they are spelled, not by
what language they come from. Comparing "Nephi" in 1830 English spelling with a Hebrew name in
scholarly transcription is not a fair comparison, so the test draws no conclusion about Hebrew,
Egyptian, Maya or Aztec. Stripping names down to consonants did not rescue it.

Sounds did not rescue it either, and the way they failed is the useful part. In sounds, the
held-out check passed: names went back to their own list 59 percent of the time, among 11 lists.
But the King James names in scholarly dress still went mostly to the Hebrew inscriptions, 47
percent, and only 8.5 percent to the King James list.[[ref:data/lab/names/sounds.json]] The
coarser version, with sounds merged into Dolgopolsky's ten classes as linguists do to compare words
across languages, did no better (10 percent) and also missed the held-out bar.

| King James names, as scholars transcribe the Hebrew | Sent to the King James list | Sent to the Hebrew inscriptions |
| --- | --- | --- |
| Letters (the first design) | 7.6% | 46.9% |
| Sounds | 8.5% | 46.8% |
| Sound classes | 10.0% | 42.7% |

<!-- fig:bom108_spelling -->

So this was not only spelling. A Bible name said in English is a different sound from the same name
said in Hebrew: *joxua* against *yahoxu*, *jeremia* against *yarimyahu*. The English forms came
through Greek and Latin, and they sound like it. And the model did recognise Hebrew as Hebrew: given
Bible names in their Hebrew sounds, it sent them to the Hebrew inscriptions. What it cannot do is
see through the English form to the Hebrew behind it, and nothing working on English forms can. A
Hebrew name brought into English the King James way would sound like a King James name, not like a
Hebrew one.

**The result.** What can be compared fairly is lists that are all in English spelling.[[ref:data/lab/names/result.json]]

<!-- fig:bom108_closest -->

| Names | Closest to King James | Closest to classical | Closest to the 1790 census |
| --- | --- | --- | --- |
| Book of Mormon, non-biblical | 55% | 20% | 11% |
| Spalding, Swift and Ossian together | 19% | 23% | 33% |
| Book of Mormon names with letters shuffled | 38% | 16% | 14% |
| *The Chronicles of Eri* (1822), invented names | 18% | 24% | 31% |

The book's names look like King James names far more than other authors' invented names do. The
new row is the fairest comparison: a Bible-style book of the 1820s that presents itself as an
ancient record translated, and invents its own names.[[ref:data/lab/names/sounds.json]]

Most Bible-style books of the period did not invent names at all. Of the seven held from 1811 to
1830, five name only real people and places of their day. *The Late War* (1816) gives 66 names the
rule had not seen before, and they are Tecumseh, Pensacola, Bladensburgh and the ships *Guerriere*
and *Epervier*. *The Chronicles of Andrew* (1815) names the Creek towns of the war it tells. One
book, *The First Book of the Chronicles of John* (1812), yields none. Only Roger O'Connor's *The
Chronicles of Eri* coins names on the Book of Mormon's scale: 265, such as Ardfear, Feargus,
Cathluan and Breoccean, built from Irish. Here they are beside the book's.

| Book | Names not in any list the rule checks | Examples |
| --- | --- | --- |
| Book of Mormon (1830) | 163 | Nephi, Moroni, Zarahemla, Coriantumr |
| *The Chronicles of Eri* (1822) | 265 | Ardfear, Feargus, Cathluan, Breoccean |
| *The Late War* (1816) | 66 (real places, people and ships) | Tecumseh, Pensacola, Bladensburgh |
| *The Chronicles of Andrew* (1815) | 8 (real Creek towns and people) | Tallapoosa, Oakfusky, Packenham |
| *History of Anti-Christ* (1811) | 5 (church offices and a real heretic) | Cerenthius, Dominic |
| *The Book of Nullification* (1830) | 9 (real places and political words) | Coosawhatchie, Nullifier |
| *A Chronicle of the Chiefs of Muttonville* (1830) | 3 | Houndsburg, Lemmy, Nabby |
| *The First Book of the Chronicles of John* (1812) | 0 | none |
The shuffled row matters: the letters alone, in any order, already send 38 percent to King James;
their order adds the rest. Jaredite names, Nephite names and place names all come out alike, just
over half to King James in each group.

A second count: how many names are one changed letter, or one splice of two names, away from a King
James name? Nephi, Lehi and Laban are that close.

<!-- fig:bom108_edits -->

The Book of Mormon has 58 percent. Spalding has 35, Ossian 33, *Eri* 26, Spenser 14, Swift none.
For scale, real King James names held out of the list score 82.[[ref:data/lab/names/sounds.json]]

**Wilcox's measure, in sounds.** Wilcox and colleagues took the chance of each sound in each place
in a name, measured against ordinary English, and compared lists by those profiles. They found the
Book of Mormon's names far from Spalding's and near real names. Rebuilt in sounds with the
dictionary's English words as the base, the same holds: the book's profile is 0.012 from the
census first names and 0.046 from Spalding's. But it is just as near to *Eri*'s invented names,
0.011.[[ref:data/lab/names/sounds.json]] On this measure, invented names from a Bible-style book of
1822 look as "real" as real ones. Spalding's few names (42) are simply unusual; they do not stand for
invented names in general.

**The ancient lists in King James dress.** The spelling check points to the fair comparison: put
the ancient lists into King James spelling first, the way the translators spelled Hebrew names,
and compare after that. The rules for doing it should come from data, not from me. DAHPN gives the
Bible's names in the same scholarly transcription as its inscription list. I joined 1,179 of them
through their pointed Hebrew to Strong's lexicon, and through Strong's numbers to the King James
text, which gives each name's King James spelling.[[ref:data/lab/names/render.json]] A program
then learned, from 80 percent of the King James spellings, what each transcribed letter becomes in
King James spelling, and next to which letters. Nobody wrote the rules by hand. They come out as a
translator's habits would: *š* became *sh* 166 times and *s* 12; aleph became nothing 241 times;
*y* became *i* 234 times and *j* 140; *ṣ* became *z*; *k* after a vowel became *ch*, as in
Abimelech; a final long *a* often became *ah*.[[ref:data/lab/names/render.json]]

The check came first, on the 233 King James names held back from the learning. Half came out
exactly right, and 11.5 letters in 100 were wrong.[[ref:data/lab/names/render.json]]

| Scholarly transcription | Rendered by the learned rules | King James |
| --- | --- | --- |
| ʾȧbīšay | abishai | Abishai |
| ʾȧḥīmaʿṣ | ahimaaz | Ahimaaz |
| ʾilyaqīm | eliakim | Eliakim |
| ʾȧḥīnuʿm | ahineam | Ahinoam |
| ʾuhlīʾab | ohliab | Aholiab |
| ʾaytan | aithan | Ethan |

The bar was set on the test card before the run: the rendered names had to go to the King James
list at least as often as the low end of the range for the same names in their real King James
spelling. Rendered, they went there 35 percent of the time; in their real spelling, 39 percent
(range 30.5 to 47). The check passed.[[ref:data/lab/names/render.json]] Both went even more often to
the inscription names in King James dress: 54 and 49 percent. That is what should happen. Once
both lists are in one spelling, Hebrew names from inscriptions and Hebrew names from the Bible look
alike. The convention gap that sank the first two designs is closed.

The other lists did not get that far. The Judean names in cuneiform are written in a different
convention again. DAHPN gives the cuneiform spelling of 262 Bible names, and rules learned from
those failed their own check: 4 percent exact, 55 letters in 100 wrong, and the rendered names went
to the King James list 7 percent of the time against a bar of 12.[[ref:data/lab/names/render.json]]
So the cuneiform list is left out. Egyptian cannot be done this way with what is open. No list I
hold gives the King James Egyptian names (Potiphar, Asenath, Shishak) beside their Egyptologists'
spelling, and Strong's has only 41 name entries that mention Egypt, in Hebrew letters
only.[[ref:data/lab/names/render.json]] Far too few to learn rules from and hold some back. The King
James Bible has no Sumerian names to learn from at all.

**The comparison, in one spelling.** Here are the book's names and the controls against every list
in King James or other English spelling, the Hebrew inscriptions now among
them.[[ref:data/lab/names/render.json]]

| Names | King James | Hebrew inscriptions, King James dress | Classical | 1790 census |
| --- | --- | --- | --- | --- |
| Book of Mormon, non-biblical | 37% | 22% | 19% | 10% |
| Spalding, Swift and Ossian together | 16% | 8% | 22% | 29% |
| *The Chronicles of Eri* (1822) | 15% | 9% | 23% | 29% |
| Bible-style books of 1811-1830, pooled | 14% | 7% | 22% | 30% |
| Book of Mormon names with letters shuffled | 22% | 23% | 15% | 11% |

The book's names go to the Hebrew inscriptions in King James dress more than twice
as often as invented names do. But shuffling the letters of the book's names sends them there just
as often, 23 percent.[[ref:data/lab/names/render.json]] So the pull toward the Hebrew list comes
from which letters the names use, not from the order they come in. The order adds only to the King
James share. And with the Hebrew list in the comparison, no single list leads for the book any
more: King James (26 to 48 percent) and the Hebrew in King James dress (14 to 33) overlap.

**Hebrew names that are not in the Bible.** This is the comparison that could separate the two
readings, and it is worth saying first why the last one cannot. If the book's names are Hebrew
names put into English by someone steeped in the King James Bible, they should sit close to
Hebrew names in King James dress. If they were coined in the 1820s by recombining Bible names, they
should sit close to King James names, and so also close to Hebrew names in King James dress,
because those look like King James names whatever their source. Both readings predict closeness to
rendered Hebrew. What differs is closeness to the Hebrew names the Bible does *not* contain. A
recombiner of Bible names has no way to reach those, except by chance. A translator of real Hebrew
names would reach them as often as real Hebrew names do.

So I kept the 511 inscription names that are not Bible names, rendered, and made a model of the
1820s reading: 1,000 names each made of the start of one King James name and the end of another,
the lengths matched to the book's names. For each set of names, the measure is the share that goes
to the non-biblical Hebrew out of those that go to either it or the King James
list.[[ref:data/lab/names/render.json]]

<!-- fig:bom108_kjvdress -->

| Names | Hebrew not in the Bible, of Hebrew plus King James | Within one letter or one splice of a non-biblical Hebrew name |
| --- | --- | --- |
| Real King James names, held out | 50% (39 to 59) | 27% (23 to 33) |
| Book of Mormon, non-biblical | 36% (21 to 52) | 10.4% (6.1 to 14.7) |
| King James names recombined | 29% (25 to 34) | 5.8% (4.3 to 7.2) |
| *The Chronicles of Eri* (1822) | 37% (19 to 54) | 4.5% (2.3 to 7.5) |
| Spalding, Swift and Ossian together | 34% (18 to 50) | 1.8% (0.4 to 3.3) |
| Book of Mormon names with letters shuffled | 51% (36 to 66) | 3.1% (0.6 to 6.1) |

The card said in advance how to read the first column: the ancient reading is supported if the
book's range lies above the recombined names' range, the 1820s reading if it does not. It does not:
the book's 21 to 52 overlaps the recombinations' 25 to 34.[[ref:data/lab/names/render.json]] But
it overlaps the real King James names too, 39 to 59. The book sits between the two, and 163 names
are too few to place it. *Eri*'s invented Irish names land in the same place, and so do the
book's shuffled letters, which reach the top of the table. This column does not separate the
readings.

The second column is sharper, because it looks at near matches name by name. One in ten of the
book's names is a single letter or one splice from a rendered Hebrew inscription name that is not in
the Bible.[[ref:data/lab/names/render.json]] That is more than for any invented list, more than
for the shuffled letters, and almost twice the recombined Bible names' rate, though the two ranges
touch (6.1 against 7.2). It is far below real Hebrew names, 27 percent. Only one of the book's names
equals a rendered inscription name outright: Shim, the hill.

**What it means, and what it doesn't.** The names follow one clear habit: closeness to King James
names, much more than other inventors' names do, including the one Bible-style book of the 1820s
that coined names of its own. That cuts against the claim that the names are unlike anything a
fiction writer would produce; they are not random, and they are not like Spalding's, Swift's or
O'Connor's. And Wilcox's measure, the sound profile against English, does not tell real names from
invented ones once a Bible-style inventor is in the comparison.

But the habit fits both readings equally well. Someone steeped in the King James Bible, inventing
names, would produce it. So would Hebrew names brought into English in the King James way of
spelling them. King James spelling is both the model an inventor would copy and the convention a
translator would follow. Writing every list in sounds showed that the King James forms are not just
spellings of Hebrew names but English sounds, and a name brought into English the King James way
carries them whatever its origin.

Putting the Hebrew inscriptions into King James dress, by rules learned from the translators' own
work, removes that obstacle, and it passed its check. With it, the book's names lean toward Hebrew
names more than invented names do, but no more than their own letters shuffled. Against the Hebrew
names the Bible does not contain, the place where the two readings part, the book sits between
recombined Bible names and real Hebrew names, and its range takes in both. Its near matches to
those names are more frequent than the recombinations' and far less frequent than real Hebrew
names'. An ancient-record reading can point to the near matches; a nineteenth-century reading can
point to the overlap with recombined Bible names and to the shuffled letters. The test does not
settle it. It says nothing about Egyptian or the cuneiform names, which could not be rendered with
open data.

Late Period Egyptian names from Trismegistos are being fetched and will be added to the sound
comparison when the fetch finishes.

### The Great Lakes place names (BOM-110)

**The claim.** In the 1980s Vernal Holley drew a map that set Book of Mormon place names beside
towns in the region around the Great Lakes: Angola and Angola, Alma and Alma, Oneida and Onidah,
Lehigh and Lehi, Tecumseh and Teancum, Monroe and Moroni, about 29 pairs in all. His point was that
Joseph Smith took the names from the country he knew. Replies have gone through the pairs one by
one. A response published by FAIR judged 17 of the 29 invalid, mostly because the town was named
after 1829.

**The logic.** If the names came from Joseph Smith's surroundings, the region around his home
should hold more of them than other regions do. That is the whole inference, and it needs a
number Holley's map does not give: how many pairs would a map of anywhere else give? A list of 57
short, unusual names held against a map with tens of thousands of place names will always find
partners. The question is whether western New York finds more than its share.

**What each reading expects.** If the book was written in the 1820s and its author drew on local
names, the region around Palmyra should stand out against other regions. If it was written in the
1820s from other sources, or invented, there is no reason for it to stand out.

Readers who take the book as an ancient record expect no excess either. Its names would be ancient
names. That holds whichever setting a believer prefers. On the Mesoamerican view (John Sorenson, and
most Latter-day Saint scholars who have written on it) the events took place far from New York. On the
"Heartland" view, which puts them in the Mississippi and Ohio valleys and around the Great Lakes,
the land is the right one but the towns are not: almost all of them were named by settlers after
1780, from the Bible, from Europe, from the classics or from Native words. An ancient name could
reach a modern map only through a Native name, and the pair that is sometimes offered that way,
Oneida and Onidah, is a single pair.

So a Palmyra region that stood out would point to local borrowing. An ordinary one would remove the
map as evidence, without telling the other readings apart.

**Their way first.** I scored the 29 pairs as the FAIR response lists them, read through an AI
summary of that page. Every pair was scored by one fixed spelling rule. Nine pass.
Seven of the nine are Bible names, spelled the same or nearly so in both lists: Jerusalem, Jordan, Boaz, Midian,
Ramah, Helam and Noah. The other two are Angola and Alma, both towns named after 1830 by the dates
the response gives. Under a looser rule 24 pass. Five fail even then: Tecumseh and Teancum, Monroe
and Moroni, Kiskiminetas and Kishkumen, Jacobsburg and Jacobugath, Ripple Lake and Ripliancum.
Fifteen of the 29 modern names appear in gazetteers printed before 1830, and six as New York
entries, Oneida among them.

**Holley's own list, against his own maps.** A summary of a reply is a weak way to know what
Holley printed. His third edition (1992) is posted free to read, with his list ("Modern Maps /
Book of Mormon") and his two maps of the Great Lakes: one with the modern names, one with the
book's names laid on the same ground. I took the list straight from his text, by rule. It has 29
rows, and 28 of them are FAIR's pairs. FAIR's list has Midian, which Holley's printed list does
not; Holley's has Oneida twice (the town and Oneida Castle), and spells one pair Conner and
Comner where FAIR has Connor and Comnor.[[ref:data/lab/setting/placenames/result_holley.json]]

Then the maps. Two models each read both maps and listed every name printed on them, blind to
each other and to the list. This was a simulated reading by an AI model (sonnet, then opus), not a
person. Both passed a plain check first: each found both lakes and all seven of the names any
reader sees at once (Oneida, Angola, Rama, Alma, Jerusalem, Moraviantown, Tecumseh). The two
readings agree on 28 of the 29 rows (kappa 0.93). The one difference is Morin, which one model
read as "Morik".[[ref:data/lab/setting/placenames/result_holley.json]]

Only about half of Holley's list is on his maps. Thirteen rows are on both maps by both readings
(fourteen by opus's). The other fifteen are on the list only.

| | On both of Holley's maps | On his list only |
| --- | --- | --- |
| Rows | 13 (14 by one reading) | 15 |
| Pass the strict rule | Alma, Angola, Jerusalem, Rama | Boaz, Hellam, Jordan, Noah |
| Fail even the loose rule | Kishkiminetas, Jacobsburg | Monroe, Ripple Lake, the Minonion lands |
| The rest | Agathe, Lehigh, Moraviantown, Oneida (twice), Shiloh, Tenecum; Morin in one reading | Antrim, Antioch, Conner, Ephrem, Mantua, Minoa, Omer, Sodom |

Scored by the same rule, Holley's printed list gives what FAIR's gave: 8 rows pass the strict
rule (FAIR's 9 less Midian) and 24 the loose one. Of the 13 pairs Holley drew on his maps, four
pass the strict rule, and three of those (Alma, Jerusalem, Rama) are Bible names or close to them.
Two small differences come from his own spelling. He prints Tecumseh as "Tenecum (Tecumsah)",
which brings it within the loose rule of Teancum. And his list says "Ephrem, Saint" where his map
says "St. Ephraim".[[ref:data/lab/setting/placenames/result_holley.json]]

**What I added: a count of what chance gives.** I took the book's own place names, set aside the
147 it shares with the Bible, and kept the 57 that are its own. Then I counted how many of the 57
match a place name within 500 km of Palmyra, under one rule. Then I did the same around a few
hundred other points in the English-speaking world, each region holding about as many place names
as the circle around Palmyra, and around seven named cities, Mexico City, Guatemala City and Mérida
among them. Place names come from GeoNames, the open world gazetteer of about ten million entries.

Control lists went through the same count: Swift's invented names from *Gulliver's Travels*,
Spalding's from his manuscript, the names in Ossian and in Spenser's *Faerie Queene*, invented names built to sound like the Bible's, and real Bible
place names. And because today's map is not the map of 1829, the period gazetteers went through it
too: Spafford's gazetteers of New York (1813 and 1824) and three national gazetteers of the 1820s.

**The check.** Two parts. The spelling rule had to find real variant spellings of the same place
while almost never matching two different places. And a planted case: New York's own place names,
each with one letter changed, had to make the Palmyra region stand out.

The planted case passed every time, 20 of 20. The spelling rule taught me something. The best test
set for it was in one of the period gazetteers: Worcester's 1823 gazetteer prints its own variant
spellings ("Delfino, or Delvino"), 4,365 pairs of them. No single setting does both jobs. Strict
enough to keep random matches under 1 in 10,000, the rule finds 21 percent of the printed
variants. Loose enough to find 62 percent, it matches unrelated names about 2 times in 1,000. That
trade-off is a finding in itself: spelling alone cannot tell a borrowed name from a chance
likeness at a rate that would settle a list of 29 pairs. So both settings are reported, and the
strict one is the verdict.

**The result.**[[ref:data/lab/setting/placenames/result.json]]

| Rule | Matches near Palmyra | Typical far-away region | Where Palmyra ranks |
| --- | --- | --- | --- |
| Strict, within 500 km | 6 of 57 | 9 of 57 | 27th percentile of 232 regions |
| Strict, within 150 km | 2 of 57 | 2 of 57 | 63rd percentile of 374 |
| Loose, within 500 km | 50 of 57 | 49 of 57 | 77th percentile of 232 |

<!-- fig:bom110_regions -->

Palmyra is an ordinary region. Under the strict rule it does a little worse than most: 178 of 232
regions do as well or better. The six local matches are Alma, Ani, Gid, Josh, Corihor (against
"Corridor") and Mormon, and none of the six appears as a New York place in any gazetteer printed
before 1830. Under the loose rule nearly every name matches something nearly everywhere. With a
loose enough rule and a big enough map, any list of short names finds partners.

The control lists show what the count can and cannot see. Swift's invented names put Palmyra at
the 1st percentile and Spalding's at the 22nd. Real Bible place names put it at the 86th, because
the north-east of the United States is full of Bible-named towns. That is the pattern a borrowed
list would show, and the book's names do not show it.

<!-- fig:bom110_lists -->

The period gazetteers agree under the strict rule: none of the 57 names has a close match among
the New York entries of Spafford's two gazetteers or the three national ones. Under the loose rule
there is a lean. In two of the three national gazetteers, New York has more loose matches to the
book's names than any other English-speaking state or country. For comparison, the four literary
control lists (Swift, Spalding, Ossian, Spenser) put New York first in 2 of their 12 list-and-gazetteer cases.

So I tested the lean on its own. I drew 1,000 lists of 57 names with no tie to New York, each
matched to the lengths of the book's names, and ran them through the same three gazetteers and
the same loose rule. How often does such a list put New York first in at least two of the three?

| Lists of 57 names | New York first in 2 or 3 of the gazetteers | 95% range |
| --- | --- | --- |
| The Book of Mormon's | yes (2 of 3) | one list |
| Invented names that sound like the Bible's | 12% of 1,000 | 11 to 15% |
| Swift's, Spalding's, Ossian's and Spenser's coinages | 11% of 1,000 | 9 to 13% |
| Real Bible place names | 33% of 1,000 | 30 to 36% |

<!-- fig:bom110_lean -->

About one list in eight does what the book's list does, with names made up from nothing in New
York. Real Bible place names do it one time in three, because New York's towns took Bible names.
So the lean is what chance gives under the loose rule. The strict rule does not show it at
all.[[ref:data/lab/setting/placenames/result_lean.json]]

**What it means, and what it doesn't.** As a whole, the Great Lakes map is what chance gives: the
book's own place names match towns near Palmyra no more often than towns anywhere else, and less
often than real Bible names do. That removes the map as evidence that the names were taken from
local towns. It does not show where the names did come from, and it does not separate an ancient
origin from an 1820s one that did not draw on local names. A count of this kind cannot see one or
two real borrowings among 57 names; Oneida and Onidah is a single pair, and no count can speak to
it. The regional comparison uses today's map, with the period gazetteers as a check, and the
matching is spelling reduced to sound by one rule. Holley's maps were checked by two models
reading them, not by a person.

### New Testament wording before Christ (BOM-124)

**The claim.** Most of the Book of Mormon is set before the birth of Christ. Nephi writes about 600
BC, Alma about 80 BC. Yet these writers often use phrases that, in English, belong to the New
Testament: words of Paul, of John, of the Gospels. Nephi speaks of "the Lamb of God"; Alma asks
whether his hearers have "experienced a change of heart", and speaks of "faith, hope and charity".
Critics have pointed to this since the nineteenth century.

**The logic.** The critics' inference is simple. A writer of 600 BC could not quote Paul, who wrote
six centuries later. If the English carries Paul's wording, it came from someone who had read
Paul, in the King James Bible, which points to the person who produced the English in the 1820s.

Defenders answer in two ways. One is about translation: a translator reaches for wording his
readers know, and in 1829 the familiar religious English was the King James Bible. The other is
about content: where a prophet foresees Christ, the same subject calls up the same words. Nicholas
Frederick, in the *Journal of Book of Mormon Studies* (2015), proposed a careful way to grade
single cases. He sets aside the usual terms, quotation, allusion and echo, because they assume an
author borrowing on purpose. In their place he grades each case a *precise*, *probable* or
*possible* interaction with the New Testament, or none at all, using five tests: how much wording
is shared, how rare the phrase is in the New Testament, whether other phrases from the same New
Testament passage sit close by, whether they come in the same order, and whether the subject is
the same.

Both sides argue case by case. Nobody had measured how much New Testament wording there is, or
compared the amount with anything.

**What each reading expects.** If the book was written in the 1820s by someone steeped in the
King James Bible, New Testament wording should run through it more or less evenly, at the rate of
that writer's other religious English. There is no reason for it to wait for Christ's arrival in 3
Nephi.

On the believing reading, it depends on the view of translation. On a "loose" view, Joseph Smith
put the meaning into his own religious English, and New Testament phrasing is the kind of English
he would use: it could appear anywhere, at about the rate of his other religious writing. On a
"tight" view, in which the English wording itself was given, the phrasing is part of the revealed
text, and the question becomes why the text was given in that form; the count does not test that
view directly. Either believing view might expect more New Testament wording once Christ himself
appears and teaches in 3 Nephi.

So the test has two questions. How much New Testament wording is there, compared with real
translators and with ordinary religious writers of the period? And does it rise when Christ
arrives?

**Their way first.** There is no published number to reproduce. The claims are lists of single
cases, and Frederick's grades are a method, not a count. So I applied his method to a sample of
the cases found here (below).

**What I did.** I counted every phrase of four or five words that appears in the King James New
Testament and not in its Old Testament or Apocrypha, per 10,000 words of text. Phrases that are
common in the period's library as a whole were dropped, so ordinary English ("and it came to pass
that") does not count. The chapters that quote Isaiah or the Sermon on the Mount at length were
set aside, since there the Bible's wording is expected.

Which chapters those are was first set by eye. I then checked the list by rule: a chapter of the
1830 edition counts as a quotation chapter if at least half its words sit in runs of eight or
more words found in one book of the King James Bible. The rule had to mark 2 Nephi IX and X
(Isaiah 6 to 14) and 3 Nephi VI (the end of the Sermon on the Mount), and not mark 1 Nephi I. It
did.[[ref:data/lab/reruns/new_testament_wording/quotation_chapters.json]] It keeps seven of the ten chapters on the old list and adds none. It drops three:
3 Nephi V (33 percent quotation: Jesus's arrival, then the first half of the Sermon), 3 Nephi X
(41 percent) and Mosiah VIII (21 percent: Abinadi's sermon around Isaiah 53).[[ref:data/lab/reruns/new_testament_wording/quotation_chapters.json]] That
showed the real problem. A chapter is too coarse a unit. Either way, some quoted Bible stays in
and some of the book's own words go out: 7,710 words in long King James runs are left outside the
checked quotation chapters.[[ref:data/lab/reruns/new_testament_wording/quotation_chapters.json]] So I also counted a third way, marking quotation word by
word: every word inside such a run is set aside, wherever it stands, and nothing else is. That
third way was added after I saw the checked list, and is labelled so.

Then I placed the book's pre-Christian parts (1 Nephi to Helaman, and Ether) beside four kinds of
comparison:

- 300 sermons and 200 non-religious books printed from 1800 to 1830;
- thirteen "Bible-style" books on other subjects, written in imitation scripture, *The Late War*
  among them;
- two real translations of ancient non-Christian texts into Bible-soaked English: Whiston's
  Josephus, on Old Testament times, and Sale's Koran (1734);
- Joseph Smith's other dictated texts: the Book of Moses (the material he added to Genesis in
  his revision of the Bible) and his revelations.

And I measured whether the rate steps up at 3 Nephi, with a bar set in advance: at least half
again as much.

**The check.** Two tests with known answers came first. Each New Testament book, scored against
phrase lists built without it, had to outscore the Old Testament books. And sermons had to outscore
non-religious books at least 80 percent of the time.

Both passed. Every New Testament book outscored every Old Testament book, and sermons beat
non-religious books 88 percent of the time. The check also showed what the measure is. An Old
Testament book held out of the lists did not score zero: the typical one scored 66, because
ordinary biblical phrasing turns up in the New Testament too. So these numbers are for comparing
texts with each other. They are not counts of New Testament quotations.

**The result.**[[ref:data/lab/reruns/new_testament_wording/result.json]]

<!-- fig:bom124_compare -->

| Text | New Testament-only phrases per 10,000 words |
| --- | --- |
| Non-religious books, 1800 to 1830, typical | 14 |
| Bible-style books (*The Late War* and twelve more), typical | 54 |
| Sale's Koran (1734 translation) | 57 |
| Sermons, 1800 to 1830, typical | 64 |
| Josephus on Old Testament times (Whiston's translation) | 74 |
| **Book of Mormon before Christ** (1 Nephi to Helaman, and Ether) | **195** |
| Book of Moses, the text added to Genesis | 220 |
| Book of Mormon, 4 Nephi to Moroni | 236 |
| Joseph Smith's revelations | 261 |
| Book of Mormon, 3 Nephi | 316 |

The book's own rows depend on how the quotations are set aside. 3 Nephi most of all, because the
first half of the Sermon on the Mount is New Testament wording by design:

| Part of the Book of Mormon | Old list, by eye | Checked list, by chapter | Word by word (added later) |
| --- | --- | --- | --- |
| Before Christ (1 Nephi to Helaman, and Ether) | 195 | 195 | 193 |
| 3 Nephi | 281 | 316 | 307 |
| 4 Nephi to Moroni | 236 | 236 | 229 |
| Rise from 3 Nephi on (likely range) | 1.32 (1.04 to 1.62) | 1.43 (1.12 to 1.81) | 1.39 (1.10 to 1.74) |
| Percentile among the 300 sermons | 93 | 93 | 93 |

The part before Christ hardly moves, whichever way the quotations are set aside.[[ref:data/lab/reruns/new_testament_wording/result.json]][[ref:data/lab/reruns/new_testament_wording/result_approximate_list.json]][[ref:data/lab/reruns/new_testament_wording/result_words_list.json]]

The pre-Christian parts of the book carry 2.65 times the New Testament wording of Josephus and
3.43 times that of the Koran, two real translations into the same kind of English. They carry 3.65
times that of the typical imitation-scripture book.[[ref:data/lab/reruns/new_testament_wording/result.json]] Among the 300 sermons they sit at the 93rd
percentile: high, but some preachers went higher, and below the 95th percentile set in advance as
the bar for "above sermons". The nearest texts in the table are Joseph Smith's own: his addition
to Genesis, and his revelations.

Does it rise when Christ arrives? From 3 Nephi on, the rate is about a third higher than before:
1.43 times with the checked list, with a likely range from 1.12 to 1.81 (1.32 with the old list,
1.39 word by word).[[ref:data/lab/reruns/new_testament_wording/result.json]] The bar set in advance for a step was 1.5. So there is a rise of a
third or more, and on every list the evidence cannot say whether it reaches a real step.

Book by book, the rates are uneven, and they do not follow the story's calendar. 1 Nephi, set six
centuries before Christ, has a higher rate (255) than Alma or Helaman (185 and 171), which are set
in the last century before him. Part of 1 Nephi is Nephi's vision of the Messiah (1 Nephi 11 to
14), which is about the same subject as the Gospels. The small books rest on so few words that
their rates mean little alone.

<!-- fig:bom124_books -->

**Calendar, dictation or narrator?** The book was not dictated in the order it is printed. On the
usual reconstruction Joseph Smith began at Mosiah, went on to the end of Moroni, and dictated the
small plates (1 Nephi to Words of Mormon) last. "Therefore" and "wherefore" switch in that order,
not the printed one (BOM-120). So I put the New Testament counts through the same comparison. The
text outside the quotation chapters was cut into blocks of 2,000 words and laid out twice, in page
order and in dictation order, and in each the best single switch point was found. Those two were
set against one rate before 3 Nephi and one after (the story's calendar), one rate per narrator
(the small plates' writers, Mormon, Moroni), and one rate for the whole book. Each is scored by
BIC, a measure of fit that is charged for every number the explanation gets to choose. Lower is
better, and as in BOM-120 a gap of 10 decides. I ran it three times, once for each way of setting
the quotations aside, and the answer turned on that choice.[[ref:data/lab/reruns/new_testament_wording/order.json]][[ref:data/lab/reruns/new_testament_wording/order_approximate_list.json]][[ref:data/lab/reruns/new_testament_wording/order_words_list.json]]

| Explanation | BIC above the best: old list, by eye | Checked list, by chapter | Word by word (added later) |
| --- | --- | --- | --- |
| The story's calendar | 16.8 | 0 | 0 |
| One switch in dictation order | 0 | 11.9 | 7.8 |
| One switch in page order | 53.5 | 58.1 | 47.8 |
| One rate per narrator | 64.3 | 120.4 | 97.7 |
| One rate | 73.7 | 117.5 | 91.9 |

The rates behind the two leaders, with the checked list: on the calendar, 195 before 3 Nephi and
284 from 3 Nephi on; in dictation order, 182 and then 248 from early 3 Nephi.[[ref:data/lab/reruns/new_testament_wording/order.json]]

The calendar and the dictation order both put the step at 3 Nephi. Where they part is the small
plates. On the story's calendar they are six centuries before Christ and belong with the low part.
In dictation they came last, after 3 Nephi, and their rate (236) is with the high part. With the
old list, dictation order won by 16.8. With the checked list the calendar wins by 11.9, and word by
word it leads by 7.8, short of the 10 that decides.[[ref:data/lab/reruns/new_testament_wording/order.json]][[ref:data/lab/reruns/new_testament_wording/order_approximate_list.json]][[ref:data/lab/reruns/new_testament_wording/order_words_list.json]] The difference is 3 Nephi
V: the old list set the whole chapter aside, and the other two keep Jesus's arrival and, in the
checked list, the first half of the Sermon on the Mount, which lifts 3 Nephi and so the calendar.
So the earlier finding, that the rate follows the order of dictation, does not hold up: it rested
on one chapter's treatment. What holds on every list is that narrator explains almost nothing,
and that page order without a step at 3 Nephi fits badly.

Two cautions. Part of the small plates' rate is Nephi's vision of the Messiah, whose subject is the
Gospels', so subject matter pulls the same way. And with the quotation chapters left in, the
calendar wins easily (by 62), because 3 Nephi's copy of the Sermon on the Mount is New Testament
wording by design.[[ref:data/lab/reruns/new_testament_wording/order.json]]

No single part of the New Testament dominates. The Gospels and Acts supply 62 percent of the
phrases and make up 60 percent of the New Testament's words; Paul 22 percent against 24; Hebrews,
the other letters and Revelation about their share too.

**Quotation or shared vocabulary? Frederick's grades on a sample.** The count says how much New
Testament wording there is, not what kind. Frederick's method asks of each case how close the tie
to the New Testament really is. I drew 200 of the 4,104 New Testament-only phrases in the
pre-Christian parts (with the checked list), at random, and as a comparison 100 drawn the same way
from the 300 sermons. For each, a model saw the passage with the phrase marked, the New Testament
verses that hold it, how many verses hold it, and the other New Testament phrases in the same
paragraph, and graded it by Frederick's five tests. It was not told what the text was. A second,
larger model graded the same 300 blind (simulated judging by an AI model, both times).[[ref:data/lab/reruns/new_testament_wording/grades.json]]

The check came first: Frederick's own worked cases, graded the same way, had to come out as he
graded them in at least 7 of 8. They did not. The first model matched him in 4, the second in 5.[[ref:data/lab/reruns/new_testament_wording/grades.json]]
Both got his ends right: Mosiah 16 with 1 Corinthians 15 is precise for both, and the second
model called his throwaway case, "hear the word of God" in Mosiah 25:20, shared vocabulary as he
did. Where they miss, it is by one step in the middle: 1 Nephi 6:5 ("are not of the world") is
probable for Frederick and possible for both models; Jacob 4:5 is possible for him, probable or
precise for them. So I tried a second way, after seeing that miss: the model only marks which of
the five tests a case meets, and the grade follows from the count, as it does in Frederick's own
cases (four or more tests, precise; three, probable; two, possible; fewer, none). It missed too:
4 and 5 of 8, with the middle cases still off by a step.[[ref:data/lab/reruns/new_testament_wording/grades_criteria.json]] So the models' middle grades
are not Frederick's, and what follows is a model's grading by his tests, not his grading. (A fault in the first questions, which hid the New
Testament verse for phrases pieced together from two verses, was found after the first answers;
208 questions were rebuilt and asked again, and the first answers set aside.)

What holds under both models is the split between shared vocabulary and close interaction:

| Grade (a model's, by Frederick's tests) | Book before Christ, model 1 | Book before Christ, model 2 | Sermons, model 1 | Sermons, model 2 |
| --- | --- | --- | --- | --- |
| Precise | 1 of 200 | 9 of 200 | 47 of 100 | 59 of 100 |
| Probable | 12 | 19 | 15 | 7 |
| Possible | 38 | 25 | 7 | 7 |
| None (shared vocabulary) | 149 (75%) | 147 (74%) | 31 (31%) | 27 (27%) |

The two models agree well: kappa 0.67, and 0.82 when a one-step difference counts as half.[[ref:data/lab/reruns/new_testament_wording/grades.json]]
In the second way, counting tests, they agree less (kappa 0.43) and are more generous: shared
vocabulary falls to 69 of 200 (first model) and 120 of 200 (second), and "possible" rises.[[ref:data/lab/reruns/new_testament_wording/grades_criteria.json]]
What holds in every reading, both ways and both models, is the comparison: the book's phrases are
graded precise far less often than the sermons' (1 to 15 of 200, against 41 to 59 of 100).[[ref:data/lab/reruns/new_testament_wording/grades_criteria.json]]
On the first way of asking, three in four of the book's New Testament phrases are ordinary New Testament
English woven into the book's own sentences, not a passage being recalled. The sermons are the
reverse: about half of their New Testament phrases are open quotation, a preacher citing his text.
The book seldom quotes the New Testament before Christ; it talks like it.

**Paraphrase.** Exact phrases miss New Testament ideas put in other words. So I scored meaning
too, with the model behind the study's meaning index. Every King James verse was turned into a
point in that model's space. Each text was cut into windows of 40 words, and each window got a
lean: how much closer it sits to its nearest New Testament verse than to its nearest Old
Testament or Apocrypha verse. A window that leans far enough toward the New Testament, and holds
no exact New Testament phrase, counts as paraphrase. "Far enough" was fixed before the book was
scored, on Charles Thomson's 1808 translations, which say the King James's things in other words:
the line that only 5 percent of his Old Testament windows cross. The check passed easily. The lean
told his New Testament from his Old with an AUC of 0.99, and 98 percent of his New Testament
windows crossed the line.[[ref:data/lab/reruns/new_testament_wording/paraphrase.json]]

Then the result, per 10,000 words:

| Text | Paraphrase windows per 10,000 words |
| --- | --- |
| Book of Mormon before Christ | 51 |
| Book of Mormon, 3 Nephi on | 44 |
| Book of Moses (Old Testament revision 1) | 16 |
| Joseph Smith's revelations (Revelation Book 1) | 56 |
| Bible-style books, typical | 71 |
| Josephus on Old Testament times | 75 |
| Non-religious books, 1800 to 1830, typical | 117 |
| Sermons, 1800 to 1830, typical | 122 |
| Sale's Koran | 118 |[[ref:data/lab/reruns/new_testament_wording/paraphrase.json]]

The check passed, but the table shows what the measure really sees. Non-religious books of the
1820s score as high as sermons, and the Koran higher. The line separates Old Testament English
from everything else, not New Testament ideas from other ideas: ordinary modern prose sits nearer
the New Testament's plainer narrative than the Old Testament's poetry and law. The book scores low
for the opposite reason: its English is King James English, Old Testament in flavour, and where its
windows do lean to the New Testament they mostly hold an exact phrase already (1,507 of the 2,570
windows that cross the line before Christ).[[ref:data/lab/reruns/new_testament_wording/paraphrase.json]] So this measure adds nothing to the exact
count: it does not find a hidden layer of New Testament paraphrase in the book, and it could not
have told one from modern prose if there were.

**What it means, and what it doesn't.** The amount is real and large: far more than two real
translators of ancient texts put into the same kind of English, and more than most preachers of
the day. Most of it is not quotation: on a model's reading by Frederick's tests, three in four of
the phrases are New Testament English used in the book's own sentences, where the sermons of the
time mostly quote. A meaning-based count of paraphrase found no hidden layer beyond the exact phrases, though the measure turned out too blunt to see one. There is a rise once Christ appears in 3 Nephi, of a third or
more, short of the step set as the bar. Whether the rate follows the story's calendar or the order
of dictation now depends on how the Bible quotations are set aside: with the old list the
dictation order won, with the checked list the calendar wins, and word by word neither wins
clearly. The texts it most resembles are Joseph Smith's other dictated texts.

For the composition reading, that is what one would expect from a writer whose religious English
was the King James Bible's, and who wrote the Book of Moses and the revelations in the same years.
For the believing reading on a loose view, it is what one would expect if Joseph Smith rendered the
meaning in his own religious English, the same English as his other texts. The test does not
separate those two: both say the English is his. The rise at 3 Nephi is smaller than either
believing view might expect if the wording followed the subject closely, and larger than nothing.
On a tight view of translation the count says only that the given English is unusually rich in
New Testament phrasing, and woven in rather than quoted.

One limit stays: these are a model's grades by Frederick's tests, not his grades. Two models,
asked two ways, matched his grade on only 4 or 5 of his 8 worked cases. What holds under every
reading is the split above: the book's shared wording is mostly common vocabulary, the sermons'
mostly precise quotation.

### The grammar of the 1500s (BOM-119)

**The claim.** The Book of Mormon says "they did go" and "he did preach" where ordinary English
says "they went" and "he preached". It does this in about a fifth of its past tenses. Stanford
Carmack, who has published on the book's grammar since the mid-2010s, often with Royal Skousen,
points out that this habit belongs to a particular time. It peaked in English between about 1550
and 1600 and had mostly gone by 1700. The King James Bible uses it in under 2 percent of its past
tenses, so the book did not get it from the Bible.

**Why it would matter.** The argument runs like this. Joseph Smith, a farmer's son in 1820s New
York, spoke the English of his time, and he knew the King James Bible. If the book's grammar is
neither his English nor the Bible's, but the English of a century before the Bible, it is hard to
see where he would have got it. Carmack and Skousen take this as evidence that the English wording
came to him, not from him. Carmack's comparisons are the King James Bible and the large collection of
early printed English in Early English Books Online. In a 2018 paper he added about nine more
features of the same kind and compared the book with four Bible-style books of 1774 to 1816, *The
Late War* among them.

**What each reading expects.** For readers who take the book as an ancient record translated by
the gift of God, there are two main views of how the English came about. On the "tight" view,
which Skousen and Carmack hold, Joseph Smith read off an English text that was given to him word
for word. That text could be in any kind of English, including the English of the 1500s, so an
old habit is no surprise, and nothing else Joseph Smith wrote would be expected to share it. On the
"loose" view, he received ideas and put them into his own words. Then the English should look like
his own English, with a Bible colouring, and a 1500s habit is harder to place.

For readers who take the book as written in the 1820s, the author was writing in Bible style, as
others did. Such a writer would be expected to look like the other Bible-style books of his day,
unless he had an unusual habit of his own, or chose to pile on an old-sounding form on purpose.

So the test can ask two things. How rare is this rate in books printed after 1700? And did anyone
writing in Bible style in that period reach it?

**Their way first.** The first step was to count the way Carmack counts, and see whether his
numbers come back.

Each rate is "did" forms as a share of all past tenses. In brackets: the "did" forms, then the
simple past tenses ("went", "preached") counted beside them.

| Text | Carmack | My count |
| --- | --- | --- |
| King James Bible | 1.7% (515 / 29,780) | 1.6% (522 / 31,515) |
| Book of Mormon, "it came to pass" left out | 27.2% (1,846 / 4,951) | 23.3% (1,619 / 5,323) |
| Book of Mormon, every past tense (his later figure, with Skousen) | 20.2% (counts not published) | 19.4% (1,619 / 6,725) |
| Joseph Smith's 1832 history | 0% (0 / 88) | 0% (0 / 98) |

The King James Bible and the 1832 history match. The Book of Mormon matches his later figure. His
2015 article gives 27.2 percent because it leaves the fixed phrase "it came to pass" out of the
past tenses; he notes that counting it would bring the rate to 22.5. Leaving it out of mine gives
23.3. The remaining gap is mostly in the "did" count: he finds 1,846 by hand, my program 1,619.
So my count is the cautious one. If anything it understates the book's rate.

**What I added.** Carmack compared the book with a handful of texts. I compared it with every book
in the library, 207,471 of them printed from 1500 to 1830, counted the same way. Then three
questions. How many books printed after 1700, other than reprints of older books, reach the Book of
Mormon's rate? Do any Bible-style books, translations, or Joseph Smith's other texts reach it? And
on Carmack's other features, does any book of 1780 to 1830 match the book on all of them together?

**The check.** Before the book was placed, the count itself had to pass three tests. It had to
reproduce the published rates, as above. It had to tell books of 1540 to 1620 from books of 1760 to
1830: given one book from each period, the "did" rate had to pick the older one at least 80 percent
of the time. It did, 89 percent. And 60 "did" phrases the program found, drawn at random, had to be
read and found right at least 90 percent of the time. 59 of 60 were.

The program counts a "did" only before a word on a list of verbs, 2,996 of them, built from the
library itself, short verbs like "go" and "be" included.

**The result.** One line per half-century: how many books reach the Book of Mormon's rate.

<!-- fig:bom119_centuries -->

| Printed | Books at or above the Book of Mormon's rate | Books counted |
| --- | --- | --- |
| 1500 to 1549 | 9 | 576 |
| 1550 to 1599 | 72 | 2,636 |
| 1600 to 1649 | 75 | 7,767 |
| 1650 to 1699 | 58 | 16,008 |
| 1700 to 1749 | 0 | 1,883 |
| 1750 to 1799 | 14 | 45,013 |
| 1800 to 1830 | 15 | 132,826 |

Carmack is right about the shape. This is a habit of the 1500s and 1600s, and after 1700 it nearly
vanishes: 29 books out of 179,722. And the Book of Mormon is extreme even for its peak years. In
1550 to 1599 the typical book uses "did" in 3 past tenses in a hundred, and the Book of Mormon is in
the top 3 percent.[[ref:data/lab/reruns/emode_syntax/result.json]]

Who are the 29 after 1700? Fourteen are reprints of books written before 1700: old psalters, the
Book of Common Prayer, the sermons of Isaac Barrow, John Eliot's 1666 grammar of the Massachusett
language. Nine are the articles of impeachment against Warren Hastings in the 1780s, and the
volumes of Edmund Burke's works that contain them. There "did" is the language of a formal charge:
"the said Warren Hastings did receive". The other six are hymn books, a book of ballads written in
imitation of old ones, a verse tale by William Combe (1824) and a short comedy.

Then the Bible-style books, Joseph Smith's other texts, and the King James Bible:

<!-- fig:bom119_texts -->

None of the 20 Bible-style books on the library's list reaches the rate (their median is 0.3
percent), and none of 341 books marked as translations. Of 12,889 sermons printed from 1780 to 1830,
ten reach it. Joseph Smith's other texts, from the revelations of 1828 to the Book of Abraham of
1842, all sit between 0 and 1.6 percent.

One Bible-style book outside that list does come level. *The Chronicles of Eri* (London, 1822), by
the Irish lawyer and nationalist Roger O'Connor, is a two-volume literary invention presented as a
literal translation of ancient Irish records from a lost script. There is no record that Joseph
Smith ever read or owned it; it serves here as a control from the same decade. Its second volume
uses "did" in 19.3 percent of its past tenses, level with the Book of Mormon. Its first volume uses
it in under 4 percent. A shorter book, *The Chronicles of Andrew* (1815), reaches 13.4 percent on
about 8,000 words. So a writer of mock-ancient scripture in the 1820s did produce this rate.[[ref:data/lab/reruns/emode_syntax/result.json]]

**What kind of "did"?** A count treats every "did" alike, but they are not alike. "And they did go
forth" simply tells what happened, and that is the habit Carmack means. "I did tell him" insists on
something. "The said Warren Hastings did receive" is the fixed wording of a legal charge. "And
angels did sing" fills out a line of verse. A book can reach the Book of Mormon's rate with any of
these, so a matching rate does not mean a matching habit.

The readings expect different things here. If the book was written in the 1820s in Bible style, its
"did" should be the storytelling kind, and anyone else who reached its rate the same way should show
the same kind. A legal or verse "did" is a different habit and does not count as a match. On the
tight view the book's "did" is the storytelling kind of the 1500s, whatever other writers of the
1820s did. Either way, the fair comparison is like for like: storytelling "did" against storytelling
"did".

So I took the books in question and drew a sample of the "did" forms the program had counted in
each: up to 40 a book, and 120 each for the Book of Mormon and *Eri* vol. 2, the pair compared
most closely. An AI model read each passage and said which kind it was. This is simulated judging,
done by a model, not by a person. It was not told which book a passage came from. Before it read any
real passage it was given 42 sentences I had written with a known answer, seven of each kind. It had
to get 85 percent right and most of every kind, and it got 41. One answer that could not be read
was asked again; nothing unreadable was counted.

The Book of Mormon's "did" is almost all storytelling: 108 of the 120. Eight were emphatic ("And I,
even I, in my old age, did go up to battle"), three were questions or negatives the program had let
through, and one was not "did" with a verb at all. So storytelling "did" makes up about 17.4 percent
of the book's past tenses (95 percent range 16.2 to 18.3).

The 15 later books turn out to be something else. In the seven Hastings articles and the two Burke
volumes, between 33 and 40 of every 40 are the "did" of a legal charge. In the hymn books, the
ballads and Combe's verse tale, between 37 and 40 of every 40 are verse. Their storytelling "did"
comes to at most 3 percent of their past tenses, and in most of them the sample held none. The short
comedy comes to about 8 percent, but on 13 cases, too few to say much. None comes near the book.

*Eri* vol. 2 does. Its "did" is storytelling 113 times in 120, against the book's 108. The
difference, 4 points, is well inside chance (95 percent range from 3 points below to 11 above). Its
storytelling "did" is 18.0 percent of its past tenses, against the book's 17.4. So the second
volume of *Eri* matches the Book of Mormon in kind as well as in rate. Its first volume uses the same
kind (36 of 40) but much less of it: 3.4 percent. *The Chronicles of Andrew* is half rhymed couplets
and half Bible-style prose, and its storytelling "did" is 6.4 percent. The King James Bible's is 1.3
percent.[[ref:data/lab/reruns/emode_syntax/did_kinds.json]]

<!-- fig:bom119_kinds -->

Here are the kinds side by side: one real sentence for each kind, from the book, from *Eri* vol. 2,
from one of the Hastings articles and from one of the hymn books, each taken from the sample and
given the kind the model gave it. "None found" means the sample held none of that kind.[[ref:data/lab/reruns/emode_syntax/did_kinds_examples.json]]

| Kind of "did" | Book of Mormon (1830) | *Chronicles of Eri*, vol. 2 (1822) | Hastings articles of charge (1786) | *Divine Songs*, Muggletonian hymns (1829) |
| --- | --- | --- | --- | --- |
| Plain storytelling | "And it came to pass that the Lord **did** soften the heart of Ishmael" (1 Nephi, 1830 p. 17) | "and they **did** overbear Firgneat, and hold them in bondage" (archive.org `chroniclesoferib02ocon`) | "And he **did** require his obedience in the following authoritative style" (archive.org, 1786 articles) | none found |
| Emphatic | "And I, even I, in my old age, **did** go up to battle against the Lamanites" (Mosiah, 1830 p. 176) | "She was told their spirits needed rest; still they **did** keep the secret under guard" (archive.org `chroniclesoferib02ocon`) | "but he **did** assign, as a reason" (archive.org, 1786 articles) | none found |
| Legal formula | none found | none found | "and **did** there make war in a barbarous and inhuman manner" (archive.org, 1786 articles) | none found |
| Verse | none found | none found | none found | "'Tis Christ above, the Lord of love, / That for true saints **did** die" (archive.org `divinesongsonmug00fros`) |

The "did" rate is one of Carmack's features, and *Eri* has none of the others. No book printed
between 1780 and 1830 matches the Book of Mormon on all of them together; three books match on
three, and none on more. That sounds stronger than it is. In the check, the other features barely
told early books from late ones: given a pair, most picked the older book only 43 to 58 percent of
the time, no better than a coin, and personal "which" ("the men which") 70 percent. Some are simply
rare in every period. "If it so be" reaches the Book of Mormon's rate in one book of 1780 to 1830,
but it does not date a book, because it was never common. Only the "did" rate does that.

**Carmack's other features, one at a time.** In his 2018 paper Carmack set the Book of Mormon
beside the King James Bible and four Bible-style books: John Leacock's *American Chronicles*
(1775), Richard Snowden's *The American Revolution* (1793), Michael Linning's *First Book of
Napoleon* (1809) and Gilbert Hunt's *The Late War* (1816). For each feature he gave a count or a
share. I counted the same texts by rule and put his figures beside mine. Before counting I set what
"the same" would mean: a share within 5 points of his, a count within a fifth of his or within 2.

First, the features that are a share: how often the old form is chosen when there is a choice.
Each cell gives the share, then how many cases it is taken from.

| Feature | Text | Carmack | My count |
| --- | --- | --- | --- |
| "Did" right next to its verb, as a share of past tenses ("it came to pass" left out) | King James Bible | 1.2% (of a number not published) | 1.4% (of 31,559) |
| "Did" right next to its verb, as a share of past tenses ("it came to pass" left out) | Book of Mormon | 24.0% (of a number not published) | 22.0% (of 6,961) |
| "Did" right next to its verb, as a share of past tenses ("it came to pass" left out) | *American Chronicles* | 0.8% (of a number not published) | 2.1% (of 571) |
| "Which" for people, after those, they, them, he, him, man, men, people | King James Bible | 12.6% (of a sample, size not published) | 10.7% (of 4,168) |
| "Which" for people, after those, they, them, he, him, man, men, people | Book of Mormon | 52.0% (of a sample, size not published) | 38.0% (of 1,204) |
| "Which" for people, after those, they, them, he, him, man, men, people | the four Bible-style books | 2.2% (of about 412) | 0.7% (of 271) |
| "Which" for people, after those, they, them, he, him, man, men, people | Joseph Smith's 1832 history | 0.0% (of 12) | 0.0% (of 3) |
| A "that" clause after "cause" ("caused that they should") | King James Bible | 1.0% (of 303) | 0.8% (of 256) |
| A "that" clause after "cause" ("caused that they should") | Book of Mormon | 57.6% (of 236) | 62.8% (of 180) |
| A "that" clause after "cause" ("caused that they should") | the four Bible-style books | 0.0% (of 37) | 0.0% (of 32) |
| A "that" clause after "command" | King James Bible | 25.5% (of 167) | 25.7% (of 175) |
| A "that" clause after "command" | Book of Mormon | 77.2% (of 165) | 78.4% (of 134) |
| A "that" clause after "command" | the four Bible-style books | 25.7% (of 35) | 26.7% (of 15) |
| A "that" clause after "suffer" | King James Bible | 4.6% (of 65) | 9.7% (of 72) |
| A "that" clause after "suffer" | Book of Mormon | 62.6% (of 99) | 60.5% (of 81) |
| A "that" clause after "suffer" | the four Bible-style books | 6.9% (of 29) | 4.8% (of 21) |
| A "that" clause after "desirous" | King James Bible | 0.0% (of 3) | 0.0% (of 10) |
| A "that" clause after "desirous" | Book of Mormon | 43.1% (of 58) | 42.9% (of 56) |
| A "that" clause after "desirous" | the four Bible-style books | 0.0% (of 3) | 0.0% (of 2) |
| A "that" clause after "desire" | King James Bible | 66.7% (of 18) | 46.7% (of 30) |
| A "that" clause after "desire" | Book of Mormon | 93.1% (of 58) | 83.9% (of 62) |
| A "that" clause after "make" | King James Bible | 0.3% (of 291) | 10.6% (of 339) |
| A "that" clause after "make" | Book of Mormon | 55.6% (of 9) | 43.5% (of 46) |

Then the features that are a plain count of a rare form.

| Feature | Text | Carmack | My count |
| --- | --- | --- | --- |
| "The more part" | King James Bible | 2 | 2 |
| "The more part" | Book of Mormon | 26 | 26 |
| "The more part" | the four Bible-style books | 0 | 0 |
| "Had spake" | Book of Mormon | 12 | 8 |
| "Had spake" | King James Bible and the four books | 0 | 0 |
| "-th" right after a pronoun ("they yieldeth") | Book of Mormon | 13 | 14 |
| "-th" right after a pronoun ("they yieldeth") | the four Bible-style books | 0 | 0 |
| "Lest" followed by "shall" | Book of Mormon | 14 | 10 |
| "Lest" followed by "shall" | King James Bible | 3 (with the Apocrypha) | 1 (without it) |
| "Lest" followed by "shall" | the four Bible-style books | 0 | 0 |
| "Lest" followed by "should" | Book of Mormon | 44 | 33 |
| "Lest" followed by "should" | King James Bible | 63 (with the Apocrypha) | 50 (without it) |
| "Lest" followed by "should" | *The American Revolution* | 14 | 4 |
| "Lest" followed by "should" | *The Late War* | 3 | 3 |
| "If it so be" | Book of Mormon | 39 (2015 article) | 41 |
| "Did" + verb, every kind | *The American Revolution* | 11 | 2 |
| "Did" + verb, every kind | *First Book of Napoleon* | 1 | 1 |

Of the 65 published figures I could count, 49 come back within the margins I set, and 16 do not.[[ref:data/lab/reruns/emode_syntax/carmack_features.json]]
Most of the misses have a reason I can see, and it is nearly always a difference in what is being
counted, not a different answer.

- *"Lest".* My rule looks for "shall" or "should" within three words of "lest". Carmack takes the
  whole clause. Widening my window to ten words gives the Book of Mormon 13 and 42, against his 14
  and 44. (I tried that after seeing the gap, so it is a check, not the rule.) His King James counts
  include the Apocrypha; mine do not.
- *"Had spake".* My rule finds every "had spake" in the 1830 printing: there are 8, and 49 "had
  spoken". Carmack counts 12 and 48 in Skousen's *Earliest Text*, which restores readings from the
  manuscripts. The gap is in the text, not the rule.
- *Personal "which".* Carmack's Book of Mormon figure is an estimate from a sample; I count every
  case the rule finds. "Them that", "him that" and "he that" are common in the book (387 of the
  1,204), and I cannot tell how his sample treated them. In Leacock he also counts names ("Joshua
  which", "Caleb which"), which my rule does not look for. On any count, the book uses personal
  "which" several times as often as the King James Bible's tenth, and the Bible-style books barely
  use it.
- *"Did" in Snowden.* Nearly all of Snowden's "did" is inverted ("thus did many of the people
  forsake", "neither did they pity"). Carmack counts every inversion, including those after
  "neither". My rule leaves out "neither did" and allows only a short subject after "thus did". It
  makes no difference to any comparison here: 11 or 2, out of some 2,300 past tenses.
- *"Desire" and "make".* Carmack counts "desire" only where the two subjects differ. My rule cannot
  see that. For "make", it misses the bare infinitive ("make him go") and catches some "made ... that
  ... should" that is not this construction. These two rows are my rule failing, not his figure.
- *Snowden's text.* The scan of Snowden I first used reads the old long s as "f" or "l" ("fhould",
  and "left" for "lest"), so it showed no "lest" at all. I switched to a clean transcription of the
  same 1802 edition (the scan's counts are kept beside it in the results file). Even then I find 4
  "lest ... should" against his 14, and I cannot say why.

"Plural was" and impersonals ("it supposeth me") have no published counts to compare; my counts are 5
and 22 in the Book of Mormon and none in the four books.

**The last two features, read case by case.** Two of Carmack's features no rule could count. One is
agentive "of": naming the doer of a passive with "of" where later English uses "by" ("Moses was
commanded of the Lord"). Whether a phrase is that, or just "of" in another sense ("composed of",
"accused of", "numbered of them"), takes reading. The other is the "-th" plural: "-th" on a verb
whose subject is plural, or "I", "we" or "ye", as in "men drinketh damnation". Finding the subject
takes reading too.

The readings expect different things. On the tight view, a text given in the English of the 1500s
and 1600s would use both at that period's rates, and would not simply copy the King James Bible's
habits. A Bible-style writer of the 1820s would be expected to use agentive "of" where the Bible
does, and the "-th" plural hardly at all, since by 1800 it had almost gone even from writers who
imitated the Bible.

So a program found every candidate: every word in "-ed" before "of" or "by", 1,751 of them, and
every verb in "-eth" not right after "he", "she" or "it", 10,242 of them, in the book, the King
James Bible and Carmack's four Bible-style books. An AI model read each one and said what it was.
This is simulated judging, by a model, not a person. Before it read any real passage it was given 54
sentences I had written with known answers. On the "-th" sentences it first got 28 of 30, but two
of six plural nouns wrong, short of the bar I had set for each kind. Both misses were collective
nouns ("the wicked seeketh", "the people murmureth"), which in King James English often take a
singular verb, so the sentences were mine to fix: the instructions now say a collective noun counts
as singular unless the passage treats it as plural, the two sentences were replaced, and the second
check got 30 of 30. On agentive "of" it got 23 of 24.

Reading the cases it counted, I still found plain mistakes: 51 King James "numbered of" ("those that
were numbered of them", where "of" picks out a group), "begged of", "demanded of". So every case it
counted, and 200 of the rest for each feature, were read again by a second, different model, blind
to the first. They agreed well but not perfectly: kappa 0.54 on agentive "of" and 0.65 on the "-th"
plural. A case counts below only if both readings count it.[[ref:data/lab/reruns/emode_syntax/two_features.json]]
Of the 200 they had not counted, the second reading would have counted 8 for agentive "of" and none
for the "-th" plural, so little is missed.

Each row is one text. "Of" share: of the passives whose doer is a living being, the share naming it
with "of". The "-th" plural is a count, then how many of those follow a noun, then the rate per
10,000 words.

<!-- fig:bom119_agentive -->

| Text | Agentive "of", Carmack | Agentive "of", both readings | "-th" plural, Carmack | "-th" plural, both readings | of which after a noun | "-th" plural per 10,000 words |
| --- | --- | --- | --- | --- | --- | --- |
| King James Bible | 72% (sample, size not published) | 69% (146 of 213) | not published | 20 | 15 | 0.2 |
| Book of Mormon (1830) | 46% (sample, size not published) | 28% (59 of 212) | close to 150 | 186 | 78 | 6.9 |
| *American Chronicles* (1775) | 0% (of about 10) | 0% (0 of 4) | 5 | 10 | 2 | 6.8 |
| *The American Revolution* (1793) | 7% (3 of 43) | 7% (5 of 70) | 2 | 4 | 3 | 0.8 |
| *First Book of Napoleon* (1809) | 15% (4 of 27) | 16% (4 of 25) | 0 | 1 | 1 | 0.4 |
| *The Late War* (1816) | 2.5% (1 of 40) | 0% (0 of 77) | 0 | 0 | 0 | 0.0 |

Carmack also counts "commanded of" and "commanded by". The book has 10 and 3 (his 9 and 3); the King
James Bible 0 and 3 (his 0 and 4).[[ref:data/lab/reruns/emode_syntax/two_features.json]] By the
margins set for his other features, 12 of these 15 published figures come back. The three that do
not:

- *The book's agentive "of".* I find 28 percent, against his 46. His figure is an estimate from
  Skousen's sampling, "systematic but incomplete", of a size not published; mine reads every case.
  I cannot say where the difference lies. Either way the book sits between the King James Bible
  (69) and the four Bible-style books together (5 percent, 9 of 176).
- *The book's "-th" plural.* I find 186 in the 1830 printing, against his "close to 150" in
  Skousen's earliest text. Mine counts "I saith" and "thou ... dwelleth" as he says the feature
  should, but I cannot check his list.
- *Leacock's "-th" plural.* I find 10, against his 5. His five are all among mine. The other five are
  "thou" with "-eth" ("Why boasteth thyself, thou tyrant") and "as doth the Canadians", which his
  definition would include but his count does not.

Here are the two features side by side, one real case from each text where both readings agree.[[ref:data/lab/reruns/emode_syntax/two_features_examples.json]]

| Text | Agentive "of" | "-th" plural after a noun |
| --- | --- | --- |
| Book of Mormon (1830) | "having been highly **favored of** the Lord in all my days" (1 Nephi, 1830 p. 5) | "but men **drinketh** damnation to their own souls" (Mosiah, 1830 p. 160) |
| King James Bible | "Come in, thou **blessed of** the LORD" (Genesis 24:31) | "where moth and rust **doth** corrupt" (Matthew 6:19) |
| *American Chronicles* (1775) | none found | "these letters in mine hand **witnesseth** sore against them" |
| *The American Revolution* (1793) | "was **beloved of** the people" | "and the rulers **causeth** them to err" |
| *First Book of Napoleon* (1809) | "is **despised of** men" | "there springeth and **divergeth** four mighty branches" |
| *The Late War* (1816) | none found | none found |

What holds is the shape. On every feature I could count, the Book of Mormon is far from both the
King James Bible and the Bible-style books, in his counts and in mine. Where I can count his
features by his definition, my numbers come close to his. They differ only in how many cases each
counts.

Here is what each feature looks like in the book, beside the same feature in a Bible-style book of
the period where one has it.[[ref:data/lab/reruns/emode_syntax/carmack_features_examples.json]]

| Feature | Book of Mormon (1830) | A Bible-style book of 1775 to 1822 |
| --- | --- | --- |
| Plain storytelling "did" | "their brightness **did** exceed that of the stars in the firmament" (1 Nephi, 1830 p. 6) | "Then **did** he send forth his messengers of air" (*Chronicles of Eri*, vol. 2, 1822) |
| "The more part" | "the **more part** of all our proceedings in the wilderness" (1 Nephi, 1830 p. 50) | none found |
| "If it so be" | "And **if it so be** that they rebel against me" (1 Nephi, 1830 p. 9) | none found |
| "Had spake" | "after Lehi **had spake** unto all his household" (2 Nephi, 1830 p. 69) | none found |
| "-th" after a pronoun | "for because **they yieldeth** unto the Devil" (2 Nephi, 1830 p. 107) | none found |
| "Lest" followed by "shall" | "I fear **lest** ye **shall** be cast off forever" (1 Nephi, 1830 p. 44) | none found |
| A "that" clause after "cause" | "I **caused that** they should hide themselves without the walls" (1 Nephi, 1830 p. 12) | none found |
| A "that" clause after "command" | "the Lord hath **commanded** me **that** thou and thy brethren shall return to Jerusalem" (1 Nephi, 1830 p. 9) | "And the King **commanded that** he should speak" (*American Chronicles*, 1775) |
| Plural "was" | "**they was** added to his church" (Mosiah, 1830 p. 192) | none found |
| Impersonal "it ... me" | "For **it sufficeth me** to say, that we are a descendant of Joseph" (1 Nephi, 1830 p. 16) | "**It grieveth me** to think that ignorance lieth so heavily on the bosom of the land" (*Chronicles of Eri*, vol. 2, 1822) |
| Personal "which" | "tongues, and **people which** were of his seed" (1 Nephi, 1830 p. 15) | "beware of false **prophets which** come in sheep's clothing" (*The Late War*, 1816, quoting Matthew 7:15) |

"None found" means none in Carmack's four books or in *Eri* vol. 2. The one "that" clause after
"cause" in any Bible-style text I hold is in a reprint of John Bunyan's *Holy War* (1682).

**What it means, and what it doesn't.** The book's "did" rate is real, and it is a 1500s rate. After
1700 it turns up in reprints of old books, in legal charges and in hymns, and almost nowhere else.
Read by kind, the later books that reach the rate fall away: their "did" is the "did" of a legal
charge or of verse, and their storytelling "did" is at most 3 percent of their past tenses, against
the book's 17. Bible-style books as a group do not have it, and neither does anything else Joseph Smith dictated
or wrote, including the Book of Moses, dictated about a year later in the same scriptural voice.

That fits the tight view of translation well: an English text given to him would not have to sound
like him. It is harder to fit to the loose view, since the habit is not his. For the reading of the
book as an 1820s work, it is the hard part: the author would have had a habit that is not in the
Bible, not in his other writing, and not in other Bible imitations.

**A closer look at *The Chronicles of Eri*.** *Eri* is worth pausing on, because it is the one book
after 1700 that matches the Book of Mormon's storytelling "did" in both rate and kind. It is not a
proposed source — there is no public record that Joseph Smith ever saw or possessed it. It is an
1822 literary fabrication written in London by an educated Irish barrister who wanted his invented
chronicle to read like a translated ancient record. Without copying the King James Bible (whose
storytelling "did" is 1.3 percent), he landed on the same storytelling habit at 18.0 percent of past
tenses, against the Book of Mormon's 17.4. His own two volumes even show a single writer turning the
habit on: under 4 percent in volume 1, then 18.0 percent in volume 2.

That cuts both ways. For the 1820s reading, *Eri* shows that the "did" rate and kind were not out of
reach in 1822: an author inventing ancient-sounding scripture in that decade did produce them. For
the tight-translation reading, *Eri* is still a single exception out of nearly 180,000 books after
1700, written by a very different kind of author, and it has almost none of the Book of Mormon's
other old forms — one "it grieveth me" in 130,000 words, and none of the rest. *Eri* shows the "did"
habit could be produced in the period, not that it was produced that way here, and not how the rest
of the cluster got there.

Carmack's other features mostly hold up when counted again. Where my rule can follow his definition,
my numbers come close to his. On every feature I could count, the book stands well apart from the
King James Bible and from the Bible-style books, in his counts and in mine. They are rarer than the
"did" rate, and as the check showed, most do not date a book. But a writer imitating the Bible would
have had to find them somewhere other than the Bible.

The last two features, read case by case, say the same with one turn. Agentive "of" is a King James
habit, and the book has less of it than the Bible (28 percent against 69) but five times as much as
the Bible-style books of 1775 to 1816. And it uses it with other verbs: "commanded of the Lord" ten
times, which the King James Bible never says. A writer copying the Bible would be expected to copy
the Bible's verbs. The "-th" plural is the turn. The book uses it more than 30 times as often as the King James
Bible, which is the part Carmack stresses. But John Leacock's *American Chronicles* of 1775 uses it
at the same rate, 6.8 per 10,000 words against the book's 6.9, though in a book of only 15,000 words.
So a Bible-style writer of the 1770s did reach the book's rate on this feature, as *Eri* did on
"did". The three later books, of 1793 to 1816, come nowhere near.

It does not tell who composed the text or how. Several limits apply. The past-tense count is made by
a program and is about 12 percent short of Carmack's hand count of "did". The kinds of "did" were
read by an AI model from samples of 40 to 120 passages a book (simulated judging), after it passed
the check on sentences with a known answer. Agentive "of" and the "-th" plural were read case by
case by two AI models, not by a person; the counts are the cases both agree on, and the two agree
only moderately (kappa 0.54 and 0.65). Both features are counted in the 1830 printing, not in
Skousen's earliest text, which Carmack used. Which of the 29 later books
are reprints was judged from their titles and their authors' dates, not by reading them. And the
library is thin between 1700 and 1780, about 3,500 books against more than 175,000 after 1780.

### Heard or copied? The manuscript's corrections (BOM-127)

**The claim.** Royal Skousen, editor of the critical text of the Book of Mormon, argued in 1998
("How Joseph Smith Translated the Book of Mormon: Evidence from the Original Manuscript", *Journal
of Book of Mormon Studies* 7/1) that the mistakes in the original manuscript are mistakes of the
ear. His clearest example is 1 Nephi 13:29. The scribe wrote "& exceeding great many" where the
text reads "an exceeding great many". He heard "an" as the spoken form of "and", and wrote the
ampersand. A copyist with the page in front of him makes a different kind of mistake. In the
printer's manuscript, which Oliver Cowdery copied from the original, Alma 30:52 reads "I also knew"
where the original has "I always knew". The two words look alike; they do not sound alike.

**Why it matters.** Everyone who watched the book being produced said it was spoken aloud to a
scribe. The mistakes are a way to check that from the paper itself. If the corrections in the
original manuscript are ear mistakes, the scribe was writing what he heard. If they are eye
mistakes, he was copying a page.

**What each reading expects.** For Latter-day Saints, Joseph Smith dictated the translation
while looking at the plates or into a seer stone, and the scribe wrote what he heard. That
predicts ear mistakes. It does so whether the translation was "tight" (Skousen's own view: Joseph
saw specific English words, and spelled out names) or "loose" (Joseph received ideas and put them
into his own words). Both have a scribe writing from speech.

For readers who take the book as written in the 1820s, the answer depends on how. If Joseph
composed aloud, as William Davis has argued (see "Spoken or written?" below), the scribe heard the
words, and ear mistakes are expected. If Joseph read aloud from notes or a draft, the scribe still
heard the words, and ear mistakes are still expected. Only an account in which the scribe copied
from a written page predicts eye mistakes.

So the test can separate "the scribe heard it" from "the scribe copied it". It cannot separate
the believing reading from the composed-aloud reading, because both have the words spoken.

**Their way first.** Skousen's reading is an expert's judgement, made correction by correction
over the whole manuscript, and published in full in his transcription volumes of 2001. It is not
a rule anyone can rerun. The first study did a rough version (BOM-34): a fixed list of
sound-alike word pairs, counted in the original manuscript and in the printer's manuscript. It
found 36 in the original against 8 in the copy, which agreed with him. Where Skousen names the
cause of a particular error, his call is set beside the rule's below.

**What I added.** Two things that count had lacked.

First, a written rule that sorts every correction into one kind: spelling, sound-alike, slip of
the eye (letters of similar shape, a doubled run, a line skipped between two copies of the same
word), a word jumped ahead to or repeated from just before, grammar, or other. The rule reads the
Joseph Smith Papers transcripts, which mark what was struck out and what was written in.

Second, manuscripts where the answer is known. The printer's manuscript is a copy of the
original, mostly in the same scribe's hand, so its mistakes are copying mistakes. Joseph Smith's
Bible revision gives a second pair. Its first draft of Genesis (which includes the Book of Moses)
was dictated. A second draft of the same chapters, in John Whitmer's hand, is a copy of the
first.

**The check.** Four parts had to pass before the original manuscript was scored.

- The sound rule had to join known sound-alike pairs and not join others. It joined 45 of 49 and
  none of 40.
- The printer's manuscript, a copy, had to come out at no more than 10 percent sound-alike. It
  came out at 0.6 percent (5 of 854).
- Mistakes planted in clean King James text had to be found again. Each kind was found 97 to 100
  percent of the time. For the eye-slip kinds that is close to circular, since the rule was
  written to find exactly what was planted.
- The dictated Bible draft had to show at least twice the copied draft's share of sound-alikes.

The last part could not be decided. The dictated draft has 1 sound-alike in 168 one-word
corrections, the copy 2 in 236. That is too few to tell anything. The rule set in advance said
the run would go ahead in that case, marked as unconfirmed on its own dictated reference. So the
one manuscript known to be dictated did not show the pattern the test looks for. That limits
everything below.

**The result.**[[ref:data/lab/reruns/manuscript_errors/result.json]]

| Manuscript | Sound-alike corrections | One-word corrections |
| --- | --- | --- |
| Original manuscript | 28 (3.9%) | 720 |
| Printer's manuscript (a copy) | 5 (0.6%) | 854 |
| All copied text pooled (printer's, the copied Bible draft, a letterbook of copies) | 7 (0.6%) | 1,114 |
| Oliver Cowdery in the original | 28 (4.6%) | 615 |
| Oliver Cowdery in the printer's manuscript | 5 (0.7%) | 759 |

By the rule set in advance, the original is "heard-like". The same scribe makes about seven times
as many ear mistakes, as a share of his corrections, in the original as in his own copy of it
(4.6 percent against 0.7). A difference that large would turn
up by chance about twice in a million tries.

<!-- fig:bom127_soundalike -->

**What the 28 are.** Twenty-three of the 28 are one pair of words, "there" and "their", all in
Cowdery's hand: 21 "there" written for "their", and 2 the other way. Take that pair out and the
original has 5 sound-alikes in 720, the copies 6 in 1,114. No difference. Within Cowdery alone it
is 5 of 615 against 4 of 759.

A copyist has the right spelling in front of him. A scribe taking dictation does not. So the
contrast shows that, for Cowdery, the words were not on a page before him when he wrote the
original. It does not show a broad range of mishearings. It shows one habit, repeated.

**The eye.** Skousen wrote that eye mistakes like "also" for "always" do not appear in the
original manuscript. By this rule they do, at the same rate as in the copies: 14 of 720 in the
original (1.9 percent), 20 of 1,114 in the copied texts (1.8 percent), and 3 of 168 in the
dictated Bible draft (1.8 percent). The last figure matters most. The rule's eye class fires as
often in a dictated draft as in a copy, so it does not mark copying. Some of those corrections may
be the scribe's own slips while writing fast; the rule cannot tell. Testing the rules in a
different order (jumped-ahead words before sounds) changed no count.

**A later finding.** The second draft of the Bible revision does not stop where Whitmer's copy
stops. Its later pages continue the revision in other hands, chiefly Sidney Rigdon's, and the
editors of the 2004 edition of these manuscripts (Faulring, Jackson and Matthews, *Joseph Smith's
New Translation of the Bible: Original Manuscripts*) describe that part as taken down from Joseph
Smith's dictation. Those pages were not part of the plan, so this comparison was made after the
result. There the rule finds 8 sound-alikes in 148 one-word corrections, 6 of them "there" and
"their", against 2 in 236 on the copied pages of the same manuscript. A second scribe taking
Joseph Smith's dictation shows the same habit as Cowdery. The other dictated draft, the first one,
does not.

**A fresh dictated reference.** That finding needed a dictated manuscript chosen before looking.
The Joseph Smith Papers' notes give one: the New Testament revision. Its first draft (Matthew 1 to
26) is the original, in Sidney Rigdon's hand. Its second draft opens with John Whitmer's copy of the
first, up to Matthew 26, and then carries on the revision itself, mostly in Rigdon's hand. I fixed
those roles from the editors' notes, and the page where the copy ends from the transcript's own
chapter heading, before counting a single correction.

The reference does not show the mark. Rigdon's first draft has no sound-alike at all in 242
one-word corrections. The dictated later pages of the second draft have 11 in 697 (1.6 percent),
and only one of them is "there" for "their". Whitmer's copied pages have 2 in 229 (0.9 percent).
Pooled, the dictated pages come out at 1.2 percent against the copy's 0.9: a ratio of 1.3, where
the bar set in advance was 2. A difference that small turns up by chance about half the time.[[ref:data/lab/reruns/manuscript_errors/more.json]]

<!-- fig:bom127_references -->

So the "there" for "their" habit belongs to particular scribes on particular days. Cowdery has
it in the original manuscript and not in his copy. The later Old Testament pages, chiefly in
Rigdon's hand, show it (six of their eight sound-alikes), but Rigdon's 752 one-word corrections
in the New Testament revision, which he also took down from Joseph Smith, show it once. His other
slips there are sound-alikes of the ordinary kind: "meet" for "meat", "hear" for "here", "by" for
"buy".

| Dictated reference | Scribe | Sound-alike corrections | "there" for "their" | One-word corrections |
| --- | --- | --- | --- | --- |
| Old Testament, first draft (chosen before) | several | 1 (0.6%) | 0 | 168 |
| Old Testament, second draft, later pages (found after) | Rigdon and others | 8 (5.4%) | 6 | 148 |
| New Testament, first draft (chosen before) | Rigdon | 0 (0.0%) | 0 | 242 |
| New Testament, second draft, later pages (chosen before) | Rigdon and others | 11 (1.6%) | 1 | 697 |
| New Testament, second draft, copied pages | Whitmer | 2 (0.9%) | 0 | 229 |

**Skousen's own calls, beside the rule.** Skousen's complete sorting is in his *Analysis of
Textual Variants*, which I do not hold. His 1998 article and his chapters in *Uncovering the
Original Text of the Book of Mormon* (2002) name a cause for 31 particular errors: 7 he puts down
to the ear, 21 to the eye, one to the scribe jumping ahead, and two to names spelled out. I listed
them from those texts before running the rule on any of them. Seven are corrections on the page,
and I found five of them among the rule's events. The other 24 were never corrected, so the rule
never sees them; I put each word pair through it as if it had been.[[ref:data/lab/reruns/manuscript_errors/more.json]]

The rule agrees with him twice in 29. Of his seven ear mistakes, it calls one a sound-alike: "hole"
for "whole". The rest it calls something else.

| Skousen's example | What was written | What was meant | Skousen | The rule |
| --- | --- | --- | --- | --- |
| 1 Nephi 7:5 | hole | whole | heard | sound-alike |
| 1 Nephi 17:48 | weed | reed | heard | spelling |
| Alma 57:22 | meet | beat | heard | other |
| 1 Nephi 13:24 | land | lamb | heard | other |
| Alma 30:52 | also | always | seen | other |
| 1 Nephi 8:31 | feeling | pressing | seen | other |
| 1 Nephi 12:18 | word | sword | seen | spelling |
| Mosiah 15:9 (corrected) | sanctified | satisfied | seen | spelling |

Not one of his 20 eye mistakes that the rule could classify lands in its eye class. Thirteen
land in "other" and five in "spelling". The reason is plain from the rule as written. Its
sound-alike class is for true homophones only: two words that are spelled differently and said
the same. "Weed" and "reed" are near in sound, and Skousen counts them as heard; the rule does
not. Its eye class asks for words of equal length differing only in letters of similar shape, or
a run repeated or skipped. "Also" and "always" look alike to a reader, but they are not the same
length.

So the two sortings measure different things. The rule's sound-alike count is a narrow, strict
count of homophones, and its eye count is narrower still. Skousen's calls are broad and rest on
context. That does not change the counts above, but it changes what they can say: the rule's
small eye counts in every manuscript, dictated or copied, are not evidence against Skousen's
reading of the printer's manuscript as visual. His eye mistakes simply fall outside the rule's eye
class.

**The names.** Skousen also argued that the first spelling of a new name is often phonetic, then
corrected, as if Joseph spelled it out. Of 86 names found on the surviving pages of the original,
69 are spelled the first time the way they were printed. Of the 17 that are not, 10 differ only
in a vowel. In the printer's manuscript, a copy, 13 of 123 names are first spelled differently.
Names start a little less settled in the original, but the counts are small.

**What it means, and what it doesn't.** The original manuscript carries one clear mark of
dictation: its main scribe wrote "there" for "their" over and over while taking it down, and almost
never while copying it. Outside that one pair, its corrections look like a copy's. Neither dictated
reference chosen in advance shows the mark: not the first Old Testament draft, and not the New
Testament revision in Rigdon's hand. The habit is Cowdery's, and Rigdon's on some pages, not a
property of dictation itself. The result fits every account in which the
words were spoken to the scribe, and weighs only against an account in which the scribe copied
from a written page.

That covers both the believing account and an account of Joseph Smith composing aloud. It does not
separate them. Nor does it separate a "tight" translation from a "loose" one. A "there" for
"their" tells us how a word reached the paper. It says nothing about where the speaker's words
came from, or whether he was reading something himself. A scribe reading a page aloud to himself
as he copied would also hold the words as sounds, though the printer's manuscript shows Cowdery
did not make this mistake when he copied. And since two dictated references in other hands show no
more sound-alikes than a copy, the absence of the mark would not show that a text was copied.

Limits of the evidence: the rule reads published transcripts, not the page photographs, so
letters written over other letters are missed. Most of the signal is one scribe and one pair of
words. The dictated references now number three: two chosen in advance that show nothing, and one,
found after the fact, that shows Cowdery's habit. And the rule's classes are narrower than an
editor's: beside Skousen's own calls, it names the same cause twice in 29.

### Prophets in two voices (BOM-105, BOM-99)

**The claim.** In 1992 the statistician David Holmes measured the vocabulary of Joseph Smith's
writing. His personal writing sat apart. His revelations, the Book of Abraham and the Book of
Mormon sat together. Holmes called what they share a "prophetic voice". The first study found the
same thing with heavier tools: of the eight people usually proposed as authors, the writing nearest
the Book of Mormon is Joseph Smith's revelations, and his letters and journals do not stand out the
same way.

**Why that matters.** Telling authors apart by style rests on one assumption: a writer's small
habits stay put. How often someone writes "upon" instead of "on", how long their sentences run,
which little words they lean on. Those habits are hard to fake and hard to drop, so they follow a
person from one piece of writing to the next.

Scripture voice strains that assumption. When someone writes "thus saith the Lord", the small
words change, the sentences change, the rhythm changes. If the change is big enough, a person
writing as a prophet can look like a different person from the same man writing a letter. Then two
things go wrong at once. A tool that learned a man from his letters may fail to recognise his
scripture. And a tool may pair two scripture-voice texts because they share the voice, not
because they share a hand.

So the question here is about Joseph Smith's split, not the Book of Mormon. Is the gap between his
revelations and his letters something peculiar to him? Or is it what happens to anyone who writes
as a prophet one day and to a friend the next? Nobody had checked, because nobody had put other
two-voice writers beside him.

**What each reading expects.** Latter-day Saints read the revelations and the Book of Mormon as
coming through Joseph Smith by the same gift. On the "loose" view of translation, in which he put
what he was shown into his own words, both would carry his habits in that register. On the
"tight" view, in which the words themselves were given to him, both would carry the voice of what
was given. Either way the book should sit near the revelations, and his letters, written in his
everyday voice, should sit apart. Readers who take the book as written in the 1820s expect the
same pattern for a different reason: one man wrote both, and the scripture voice was a register
he put on.

So the pattern itself does not separate the two readings. What this test can say is whether Joseph
Smith's gap is unusual. If it were far wider than other two-voice writers', that would be a fact
about him that each reading would have to explain. If it is ordinary, the split is what a change
of voice does to anyone, and it says nothing special about him either way.

**Their way first.** The first study reran Holmes (BOM-22) with all five of his measures on
10,000-word samples, and got all three of his findings back: Joseph Smith's own writing stands
alone, the prophets of the Book of Mormon do not separate from each other, and the revelations sit
with them. The split is solid. What it means is the open part.

**What I added.** Other people who wrote in both voices, with enough of each to measure. I chose
them by reading before measuring anything:

| Writer | Scripture voice | Ordinary voice |
| --- | --- | --- |
| Joseph Smith | revelations, 65,000 words | letters, journal and histories, 30,000 |
| John Wroe (English prophet, 1820s) | 255,000 | 6,000 |
| Joanna Southcott (English prophet, from the 1790s) | 53,000 | 24,000 |
| Anna Trapnel (English prophet, 1650s) | 31,000 | 31,000 |
| Richard Snowden (a history of the Revolution in Bible style) | 56,000 | 142,000 |
| Elias Smith (a tract in Bible style) | 16,000 | 108,000 |

A seventh, the Quaker Edward Burrough, was dropped at the check (below). An AI model (a simulated
reader, not a person) read five sample passages per writer and voice to confirm the labels before
any measuring. One fix came out of that: Snowden's book was printed with a poem, so verse was taken
out of his Bible-style text.

Those labels then got a blind second reading. The write-up had asked for two human readers; the
owner ruled that a second model's reading counts, so two other AI models did it, not people. Each
saw the first 300 words of every passage read by hand so far, 100 in all, with no name and no
label, and the two definitions: scripture voice (the Lord's words, a revelation, vision or trance,
or a narrative in imitation of the King James Bible) or ordinary voice (a letter, journal, life,
travel account or history in plain prose). This is simulated judging by an AI model, and every
reply was readable.[[ref:data/lab/two_voices/result_label_reading.json]]

| | First model (Sonnet) | Second model (Opus) |
| --- | --- | --- |
| Passages agreeing with the label, of 100 | 91 | 95 |
| Agreement beyond chance (Cohen's kappa) | 0.82 | 0.90 |
| Answered "unsure" | 1 | 1 |

The two models gave the same answer on 96 of 100 passages, a kappa of 0.92. No writer's label
fell below the bar set in advance (both models under 3 of 5). The misses are telling. Two of Ellen
White's five vision passages read to both models as plain history: her retelling of Paul's
conversion and her account of the Millerite movement, which sit inside her visions but are told
as narrative. Some of Anna Trapnel's trance passages read as the narration of the man who wrote
them down. And one of Joseph Smith's five ordinary passages runs from a letter to Emma into a
letter to W. W. Phelps that carries a revelation ("I the Lord God will send one mighty and
strong"). His ordinary sample, the one the first study used, holds at least some scripture voice
inside his letters.[[ref:data/lab/two_voices/result_label_reading.json]]

The first measure is the 150 commonest words (the, of, and, that), which writers use without
thinking. For each writer I measured how far the two voices sit
apart, on a yardstick set by the distance between two different people writing in the same voice.
A gap of 1.0 means a writer's two voices are as far apart as two strangers.

**The check.** Within one voice, the measure had to send passages back to their own writer at least
80 percent of the time. With seven writers, chance is about one in seven.

It missed: 0.79 in the ordinary voice. All of the shortfall was Burrough. None of his 11
ordinary-voice passages went to him. His "ordinary" sample was two unlike documents, a short
spiritual autobiography and a long report on the sufferings of London Quakers written as "we",
which he may not have written alone. A method that cannot find a writer inside one voice cannot
say anything about him across two, so he was dropped. This changed the group after a result, and
I mark it as such. The check then passed, at 0.93 and 0.92, with five writers beside Joseph Smith,
the minimum the rule allowed.

**The result, on common words.** Joseph Smith's gap is 0.92. The other five run from 0.86 to 1.22.
His is the second smallest. It stays there with King James phrases taken out (0.94) and with the
thee-and-thou words taken out (0.91). On this measure everyone who changes voice looks like a
different person, and he is no exception.[[ref:data/lab/two_voices/result.json]][[ref:data/lab/two_voices/result_encoders.json]][[ref:data/lab/two_voices/result_author_models.json]]

Can the measure still find the person across the gap? Unevenly. Three of the other five are found
across it; two of five with King James phrases taken out; four of five without the archaic words.
Joseph Smith's own score, perfect, is partly an accident: his letters are the most scripture-like
ordinary writing in the group, so they attracted 36 percent of everybody's scripture passages.

**Then the first study's own tools.** Common words are a blunt instrument, and the first study's
finding came from its two style encoders, models trained to turn a passage into a fingerprint of
its writer. Both passed the same check easily (0.93 to 0.99).

| | Common words | First encoder | Second encoder |
| --- | --- | --- | --- |
| Joseph Smith's gap between voices | 0.92 | 0.58 | 0.64 |
| The other five writers | 0.86 to 1.22 | 0.37 to 0.75 | 0.31 to 0.82 |
| His rank of six (1 = widest gap) | 5th | 4th | 3rd |
| Other writers found across their two voices | 3 of 5 | 5 of 5 | 5 of 5 |
| His letters' pull on others' scripture passages | 36% | 8% | 7% |

<!-- fig:bom105_gaps -->

The same answer: his gap sits in the middle of the group. The encoders also do something common
words cannot. Every gap is under 1.0, so each writer's two voices are closer to each other than two
different writers are, and all five others are found across their voices. They find Joseph Smith
across his too: under the first encoder, 51 of his 64 revelation passages go to his letters, and
17 of his 29 letter passages go to his revelations.

One detail runs the other way. Pair by pair, his revelations are a shade closer to John Wroe's
prophecies than to his own letters (a similarity of 0.75 against 0.73). Scripture voice still pulls
scripture voice together. Two of the writers, Southcott and Elias Smith, had text in the encoders'
training, which draws their two voices together; leaving them out does not change where Joseph
Smith falls.

**Then the author models.** The first study's other tool was a language model tuned on one
author's writing at a time, scored by how well it predicts a new passage. I tuned the smallest
size (125 million parameters) on each writer's ordinary voice and asked whether it recognises
that writer's scripture voice, with King James phrases masked, as the study did. Unmasked, the
check failed (0.63): everyone's revelations drifted to Wroe's model. Masked, it passed.

At the study's amount of training text, about 2,000 tokens per model, Joseph Smith's letters model
found none of his 51 revelation passages. The other writers ran from 7 to 89 percent. Richard
Snowden's ordinary-voice model took 57 percent of everybody's scripture passages, including 48 of Joseph
Smith's 51. At four times the text, his letters model found 45 of 46, the best of the group. At
twice the text, in between, it found 38 percent, second of six.

That looked like a story about the amount of text. A second look at the design showed it was not
the whole story. At these sizes each model sees its whole training text in a single batch, so a
different random seed changes only rounding, and repeating a run with new seeds gave the same
numbers. The thing that actually varies from one run to the next is which passage of a writer the
model learns from. So every model was trained twice more at each amount, starting a third of the way
into each writer's ordinary text and then two thirds in.

| Training text per model | From the start | A third in | Two thirds in |
| --- | --- | --- | --- |
| about 2,000 tokens | 0.00 (6th of 6) | 1.00 (1st) | 0.26 (4th) |
| about 4,000 tokens | 0.38 (2nd) | 1.00 (1st) | 0.29 (4th) |
| about 8,000 tokens | 0.98 (1st of 5) | 1.00 (1st) | 0.52 (5th of 5) |

(John Wroe has too little ordinary text for the largest amount, so those runs have five writers.)

<!-- fig:bom105_slices -->

The slice matters more than the amount. At one amount, Joseph Smith goes from first to last
depending on which few pages of his letters the model learns from. The others swing as far. At the
smallest amount Southcott goes from 0.20 to 1.00 between slices, and Trapnel from 0.89 to 0.11. The
other direction, his revelations model finding his letters, swings from 0.26 to 1.00. Every run
passed its check. Across the nine runs he comes first in four, last in two and in between in three,
which is no different from the others.

**A wider set.** The larger training amounts need plenty of text in both voices, so they ran on
five writers only. I looked for more writers with at least 15,000 words in each voice, under the
same rules. Three came in. William Blake already had enough: his long poem *Jerusalem*, which he
said was dictated to him, and his letters. Ellen White and Andrew Jackson Davis each had a book of
visions and an autobiography, but only the first chapters had been used. I added more chapters of
each autobiography, picked from the table of contents before counting a word: White's travel and
work chapters, Davis's youth up to 1842, before his trances began. In those added chapters every
paragraph that mentions a vision, a dream or an angel was dropped, so the ordinary voice stays
ordinary.[[ref:data/lab/two_voices/set_wide.json]]

| Writer | Scripture voice | Words | Ordinary voice | Words |
| --- | --- | --- | --- | --- |
| Joseph Smith | revelations | 64,886 | letters, journal, histories | 29,571 |
| Joanna Southcott | sealed prophecies | 52,729 | her account of a trial | 24,058 |
| Anna Trapnel | *The Cry of a Stone* | 31,385 | her *Report and Plea* | 30,782 |
| Richard Snowden | Revolution in Bible style | 55,977 | history of the Americas | 142,071 |
| Elias Smith | *History of Anti-Christ* | 15,656 | his life and travels | 107,614 |
| Ellen White | *Spiritual Gifts* vol. 1 (visions) | 48,079 | *Spiritual Gifts* vol. 2 (her life) | 33,967 |
| A. J. Davis | *The Principles of Nature* (trance) | 232,832 | *The Magic Staff* (his life) | 43,468 |
| William Blake | *Jerusalem* | 44,749 | his letters | 29,090 |

Others did not qualify. John Wroe's own narrative is woven together with his companions' and
cannot be separated to 15,000 words. Thomas Lake Harris left trance poems and revelations, but in
his own voice only sermons and essays, no letters or life. Richard Brothers has under 4,000 words
of visions.

Before measuring, I read five passages from each autobiography's added chapters. All ten read as
plain narrative: illness, travel, printing, school.

On the wider set, the three tools that passed before pass again, and Joseph Smith sits in the
middle each time.[[ref:data/lab/two_voices/result_wide.json]]

| | Common words | First encoder | Second encoder |
| --- | --- | --- | --- |
| Check within one voice, scripture / ordinary (bar 0.80) | 0.947 / 0.922 | 0.987 / 0.985 | 0.994 / 0.988 |
| Joseph Smith's gap between voices | 0.96 | 0.53 | 0.48 |
| The other seven writers | 0.88 to 1.24 | 0.31 to 0.70 | 0.27 to 0.70 |
| His rank of eight (1 = widest gap) | 6th | 5th | 4th |
| Other writers found across their two voices | 3 of 7 | 7 of 7 | 7 of 7 |
| His letters' pull on others' scripture passages | 8% | 28% | 15% |

<!-- fig:bom105_wide -->

His gap is inside the others' range on all three. Leaving out Southcott and Elias Smith, whose
books the encoders trained on, he is 4th of six on each, still inside. On common words with the
thee-and-thou words taken out his gap is 0.94, and with King James phrases taken out 1.01, inside
the range both times. One number moved. Under the first encoder his letters now draw 28 percent of
the other writers' scripture passages, up from 8 percent in the smaller group. On common words the
pull went the other way, from 36 percent to 8, and Snowden's history now draws most (60 percent).
Which writer's ordinary voice soaks up the others' scripture depends on who else is in the room.

The author models on the wider set ran at two amounts of training text, about 4,000 and about
8,000 tokens, each from three starting points: the start of each voice, a third of the way in, and
two thirds in. All six runs passed their check. Joseph Smith's letters model, asked to find his
revelation passages, came first of eight in three runs, fifth in one and last in two. At about
8,000 tokens it went from 98 percent from the start, to 100 percent a third in, to 50 percent two
thirds in, last of eight. The other writers moved as far. With eight writers in place of six, and
twice the text, which pages a small model learns from still decides more than who wrote
them.[[ref:data/lab/two_voices/result_wide_author_models.json]]

| About 4,000 tokens of training text | From the start | A third in | Two thirds in |
| --- | --- | --- | --- |
| Check within one voice, scripture / ordinary (bar 0.80) | 0.891 / 0.917 | 0.969 / 0.967 | 0.994 / 0.976 |
| His letters model finds his revelations | 0.38 (5th of 8) | 1.00 (1st of 8) | 0.14 (8th of 8) |
| The other seven writers | 0.22 to 1.00 | 0.14 to 0.82 | 0.23 to 1.00 |
| His revelations model finds his letters | 0.52 (3rd of 8) | 0.78 (2nd of 8) | 0.30 (7th of 8) |
| Other writers found across their two voices | 3 of 7 | 6 of 7 | 7 of 7 |

| About 8,000 tokens of training text | From the start | A third in | Two thirds in |
| --- | --- | --- | --- |
| Check within one voice, scripture / ordinary (bar 0.80) | 0.947 / 0.995 | 0.973 / 0.976 | 1.000 / 0.996 |
| His letters model finds his revelations | 0.98 (1st of 8) | 1.00 (1st of 8) | 0.50 (8th of 8) |
| The other seven writers | 0.25 to 0.96 | 0.17 to 0.96 | 0.52 to 1.00 |
| His revelations model finds his letters | 0.35 (4th of 8) | 0.79 (2nd of 8) | 0.47 (6th of 8) |
| Other writers found across their two voices | 6 of 7 | 6 of 7 | 7 of 7 |

[[ref:data/lab/two_voices/result_wide_author_models.json]]

**What it means, and what it doesn't.** The split between Joseph Smith's revelations and his
letters is not peculiar to him. On common words and on both encoders his gap is typical of people
who wrote in both voices, among six writers and again among eight, and the small author models,
once their instability is seen, give no reason to think otherwise.

That changes how the first study's main finding should be read. "The book sits closest to his
revelations" is partly a statement about voice, because scripture voice pulls scripture voice
together for everyone: his revelations are about as close to an English prophet's as to his own
letters. The finding fits the 1820s reading, in which one man wrote both. It fits the loose view of
translation, in which the English of both is his. It fits the tight view as well, in which both
carry a voice given to him. It does not choose among them. What it no longer does is point at a
person as strongly as it first seemed to.

The author-model result is a warning about the method, not about any writer. Models this small,
tuned on a few thousand tokens, are steered by which words they get, and a single run can put any
writer first or last. The first study's author models were tuned the same way, so this
instability applies to them.

The Book of Mormon was not read or scored here. Eight writers is still a small group, so
"typical" is a weak word. Several are read from uncorrected scans, and Trapnel wrote 150 years
before the rest. The labels were checked by two AI models, not by people, and they agreed with
the labels on 91 and 95 passages of 100.

### Warfare (BOM-115)

**The claim.** About a fifth of the Book of Mormon is war, and both sides read it as evidence. Dan
Vogel, in *Indian Origins and the Book of Mormon* (1986), set out what Americans of the 1810s and
1820s already believed about the mound builders: a civilised people destroyed in great wars, who
had fought from forts of earth walls topped with pickets. The book's wars, he argued, are that
picture. On the other side, the volume *Warfare in the Book of Mormon* (1990, edited by Stephen
Ricks and William Hamblin) reads the same wars as ancient: their weapons, their armour, their
seasons and their fortifications as things an ancient people would have had.

**The logic.** Each side lays the book's wars beside one tradition and lists the likenesses. If
the wars came from the 1820s, they should look like the wars the 1820s knew or imagined: the
Revolution and 1812, and the mound-builder lore. If they came from an ancient people, they should
look like ancient warfare. A list of likenesses cannot decide this, because every long war story
shares something with every other. What decides it is a rate: is the book closer to one tradition
than to the others, measured the same way for all of them?

**What each reading expects.** A writer of the 1820s telling an ancient story would leave out
muskets and cannon whatever his sources, so their absence tells little. What a nineteenth-century
origin predicts is closeness to the period's writing about ancient America, especially its
earthwork forts, or to the Bible, which every reader of the time knew.

The believing readings split by setting. On the Mesoamerican view the wars should resemble Maya and
Aztec warfare. Its readers point to Maya sites ringed by ditches and earth walls, such as Becan,
and read the book's "thick clothing" as the quilted cotton armour the Spaniards described. On the
Heartland view the earthworks of the Ohio valley are the Nephites' own forts. That reading predicts
the same match with mound-builder writing that Vogel predicts, for the opposite reason. And on any
view the English is in King James style, whether the wording was given closely ("tight"
translation) or put in Joseph Smith's own words ("loose"). So a Bible-like vocabulary is expected
on every reading, and a fair test has to allow for it.

**Their way first.** There is no number to rerun. Both are lists of parallels, with no rate for
anything else. So this is not a replication. Instead every tradition the two sides point to is
measured the same way: the Bible and Josephus; the American wars of 1775 to 1815, which the book's
first readers knew; the Spanish conquest of Mexico; and the writing of the 1810s and 1820s about
mound-builder forts and Indian wars.

One side did publish a count. John Sorenson, in the 1990 volume (reprinted in his *Nephite Culture
and Society*, 1997), assigned each Nephite military action to a month and found them bunched at the
turn of the year, which he matched to the dry season of Mesoamerica. His Table 7.1 is a dot chart.
Read off it, the counts for months I to XII are 5, 11, 5, 4, 4, 0, 0, 0, 0, 1, 12 and 6: 48 in all,
though his text says 46. Against an even spread over twelve months that pattern is far from chance
(Monte Carlo p about 1 in 100,000), and 43 of the 48 fall in his dry season, months XI to IV.[[ref:data/lab/setting/warfare/result_round2.json]]
His count reproduces. But he says himself that most of his months are inferred, from where an event
sits in a year's story or from spreading a year's events across twelve months. Only some are named
in the text.

**What I did.** Every text was cut into 500-word stretches, and a stretch was kept as a war
passage if enough of its words are war words (battle, army, slain, siege, enemy and so on). In
those passages I counted a fixed list of war terms in six kinds: weapons, armour, fortifications,
how armies are organised, what happens to prisoners, and how time is reckoned. Each text was then
placed with the tradition whose profile of terms is closest. Two controls ride along. *The Late
War* (1816) tells the War of 1812 in Bible style; Spalding's manuscript is a novel about ancient
America. If Bible diction alone pulls a war story toward the Bible, *The Late War* will show it.

**The check.** Two parts. The war-passage rule had to pass few stretches of plainly peaceful books
(Job to the Song of Solomon, the New Testament) and many of plainly martial ones (Josephus's
*Wars*, Ramsay's history of the Revolution). Then each comparison text, held out in turn, had to
land with its own tradition: 75 percent on average and at least half in every tradition.

The first part showed that the bar was wrong, not the rule. The rule passed 2.6 percent of
peaceful stretches but only 42.5 percent of the martial books' stretches, against a bar of one
half. Ramsay's first volume is half the political road to the war, and no war-word rule can pass
half of it without also passing the Psalms. So the bar for the martial books was set at 0.4. The
rule itself did not change.

The second part passed: 85 percent of held-out pieces landed with their own tradition on average
(American wars 100 percent, conquest 95, Bible and Josephus 84, mound-builder writing 60). Two weak
spots remain. The mound-builder group only just formed: five texts large enough, and their war
passages are mostly Indian wars and travel, not descriptions of earthworks. And the native
Mesoamerican annals in English were too short to form a group at all.

**The result.** The Book of Mormon has 103 war passages, about 51,500 words.[[ref:data/lab/setting/warfare/result.json]]

| Tradition | How close the Book of Mormon's war vocabulary is (1.0 = identical) |
| --- | --- |
| Bible and Josephus | 0.66 |
| Mound-builder and Indian-war writing | 0.62 |
| Conquest of Mexico | 0.62 |
| American wars, 1775 to 1815 | 0.40 |

<!-- fig:bom115_closeness -->

It is nearest the Bible and Josephus, but the gap to second place (0.04) is smaller than the gap
between any held-out Bible text and its own runner-up (0.07 at the least). So the first three are
not separated. With the chapters quoted from the Bible left out, the order is the same (0.68,
0.64, 0.63, 0.40). What is clear is the last row. The book's war passages have no muskets,
cannon, guns, bayonets or tomahawks, and count months by number ("the twelfth month"), never by
name.

The controls matter here. *The Late War* lands with the American wars (0.66), and Spalding's novel
with the mound-builder writing (0.69). Both sit further from the Bible (0.58, 0.59) than the Book of
Mormon does. So Bible diction does not by itself pull a war story to the Bible.

Some terms are the book's own. "Title of liberty", "arm-shield" and "thick clothing" appear in no
comparison tradition. "Cimeter", "heap of earth", "picket" and "decoy" are in it and not in the
Bible or Josephus. The Bible and Josephus have things it lacks: spear, dagger, helmet, trench,
garrison, ambush, tribute. A word count cannot judge the one pairing the Mesoamerican reading rests
on: the conquest histories speak of quilted or cotton armour and the book of "thick clothing", and
the two never meet as words.

**The fortifications.** Alma describes cities fortified with a ditch, a bank of earth, timbers,
pickets and towers: the features Vogel found in 1820s descriptions of earthworks, and the features
Heartland readers find in the Ohio valley. I looked for the five together. The first measure,
500-word windows, found them together nowhere: not in the Book of Mormon, not in any comparison
text, not in 300 library books. A measure on which everything scores zero says nothing, so a
second measure was added, the same for every text: the shortest stretch of words that holds all
five.

| Text | Shortest stretch with all five |
| --- | --- |
| Book of Mormon (Alma, 1830 chapters 21 and 22) | 507 words |
| Josiah Priest, *American Antiquities* (1833) | 1,419 |
| John Haywood on Tennessee (1823) | 1,888 |
| Tightest of 300 ordinary library books | 3,204 (only 14 of the 300 have all five at all) |

<!-- fig:bom115_forts -->

No comparison text packs them as close. The nearest are books about American antiquities, and the
very nearest, Priest's, was printed three years after the Book of Mormon. The nearest from before
1830 is Haywood's history of Tennessee. The Bible's war books and Josephus never name all five.

**Real earthworks, and Maya sites, as groups of their own.** The mound-builder group above mixed
two kinds of book: lore about a vanished people and their wars, and descriptions of earthworks
someone had walked. So I added the surveys as a group of their own: Caleb Atwater's survey of the
Ohio antiquities (1820), Squier and Davis's *Ancient Monuments of the Mississippi Valley* (1848),
Whittlesey's *Ancient Works in Ohio* (1850), Squier's *Aboriginal Monuments of the State of
New-York* (1850) and MacLean's *The Mound Builders* (1879). And a matching group for the
Mesoamerican reading, the free accounts of Maya and highland Guatemalan sites: Del Rio on Palenque
(1822), Juarros on Guatemala (1823), and Stephens's four volumes of travels (1841 and 1843). Later I
added the one modern survey the Mesoamerican reading names: Karl Ruppert and John Denison's
*Archaeological Reconnaissance in Campeche, Quintana Roo, and Peten* (1943), the first description
of Becan.

Surveys are not war stories. The war-passage rule finds almost nothing in them: one war passage in
all of Atwater. So these groups were compared on fortification passages instead: 500-word stretches
holding at least three fortification words, in every text by the same rule, with each text's share
of each fortification word as its profile.

The check failed first. Held-out texts went home 67 percent of the time against a bar of 75, and
the lore group sent home 1 of its 6 books. Its books split two ways: Haywood (1823) and Priest
(1833) went with the surveys, because they describe the same earthworks; Clinton (1811) and Yates
and Moulton (1824) went with the American wars, because they tell of Indian wars. By the rule set
beforehand the book is not placed on this design, and that is the result of record.[[ref:data/lab/setting/warfare/result_round2.json]]

After seeing that, and before placing the book, I tried one change: leave the lore group out. This
is a decision made after the check, so what follows is exploratory. With five groups the check
passed, 77 percent: the surveys went home 5 of 5, the American wars 8 of 8, the Bible and Josephus
4 of 6, the Maya sites and the conquest 3 of 5 each.[[ref:data/lab/setting/warfare/result_round2.json]]

| Group | How close the book's fortification passages are (1.0 = identical) | The same, with Ruppert and Denison (1943) in the Maya group |
| --- | --- | --- |
| Conquest of Mexico | 0.83 | 0.83 |
| Bible and Josephus | 0.78 | 0.78 |
| Maya sites (Del Rio, Juarros, Stephens) | 0.66 | 0.65 |
| Earthwork surveys (Atwater to MacLean) | 0.34 | 0.34 |
| American wars, 1775 to 1815 | 0.26 | 0.26 |

The book has 24 fortification passages. They sit nearest the conquest histories and the Bible, and
far from the surveys.[[ref:data/lab/setting/warfare/result_round2.json]] The surveys' fortification words are mostly "mound" (43 percent of them)
and "wall" (21), then "ditch" and "fort". The book's are wall (19 percent), tower (14), timbers and
"fortification" (12 each), stronghold (9) and gate (8): the words of a defended town, as in the
conquest histories and the Bible, more than the words of a field survey. The gap between first and
second place is 0.045, larger than the smallest gap that held-out texts needed (0.026), so by that
rule the conquest histories are nearer. Without the chapters quoted from the Bible the order is the
same. The controls land elsewhere: *The Late War* and Spalding's novel both go with the American
wars, their fortification words being mostly "fort" and "stronghold".[[ref:data/lab/setting/warfare/result_round2.json]]

Adding Ruppert and Denison changes almost nothing. Their volume has 133 fortification passages in
103,500 words, and held out it goes home to the Maya group by a wide margin (0.97 against 0.73 for
the next group).[[ref:data/lab/setting/warfare/result_becan.json]] On the design set beforehand the check still misses: 71 percent against
the bar of 75, with the lore group again sending home 1 of 6. On the exploratory five-group design
the check passes at 82 percent, up from 77, and the book's order stays the same, as the right-hand
column shows: conquest histories first, by the same gap of 0.045.[[ref:data/lab/setting/warfare/result_becan.json]] The volume's
fortification words are not about forts. "Wall" (703 times) and "mound" (278) are the walls of
buildings and the heaps of fallen temples; "tower" (76) is a masonry tower on a temple. Only 14
uses of "moat" and one of "fortification" speak of defence.[[ref:data/lab/setting/warfare/result_becan.json]]

The five-feature cluster (ditch, bank of earth, timbers, pickets, towers) reads differently. Here the
surveys come close to the book, though none as close.[[ref:data/lab/setting/warfare/result_round2.json]]

| Text | Shortest stretch with all five |
| --- | --- |
| Book of Mormon (Alma, 1830 chapters 21 and 22) | 507 words |
| Squier, *Aboriginal Monuments of New-York* (1850) | 743 |
| Squier and Davis, *Ancient Monuments* (1848) | 1,113 |
| Whittlesey, *Ancient Works in Ohio* (1850) | 1,382 |
| MacLean, *The Mound Builders* (1879) | 2,445 |
| Atwater's Ohio survey (1820) | never all five: no timbers |
| Stephens, Central America, vol. 1 (1841) | 14,736 |
| Del Rio, Juarros, Stephens's other three volumes | never all five |
| Ruppert and Denison (1943), all 28 sites | never all five: no bank of earth, no pickets |

Real earthworks in the Ohio valley and New York had ditches, earth banks and, where the surveyors
found traces, palisades. Squier's New York forts, many of them stockaded, come nearest. All of the
close ones were printed after 1830. The only survey from before 1830, Atwater's, has ditches, banks
of earth, pickets and towers but never timbers. The Maya accounts almost never bring the five
together.[[ref:data/lab/setting/warfare/result_becan.json]]

**Becan itself.** Becan is the Maya site the Mesoamerican reading points to first: a city ringed by
a ditch. Ruppert and Denison describe it as found in 1934. The city is "surrounded by the
above-mentioned moat". The moat runs "slightly over 1730 m", is "3 to 25 m" wide and "2 to 4 m"
deep, was dug into the limestone, and is crossed by seven causeways. They were not sure what it
was for: it "may have served for defense if completed".

Then, in 1970, David Webster and Joseph Ball dug it. Webster's report, *Defensive Earthworks at
Becan, Campeche, Mexico* (1976), gives the findings, and their later account, "Rehabilitating
Becán" (*Ancient Mesoamerica*, 2021, open access), sums them up along with what has been argued
since. So Becan can be read twice: as first described, and as excavated. Here are both beside the
book's fortification stretch, feature by feature. For the excavation, "found" means remains were
reported, "proposed" means someone suggested the feature but no remains are reported, and "absent"
means not reported at all.[[ref:data/lab/setting/warfare/result_becan.json]][[ref:data/lab/setting/warfare/becan_excavated.json]]

| Feature | Book of Mormon, Alma (507 words) | Becan as first described (Ruppert and Denison 1943, 8,084 words) | Becan as excavated (Webster 1976; Webster and Ball 2021) |
| --- | --- | --- | --- |
| Ditch | "ditches" 1 | "moat" 13; "trench" 2, both the excavators' own test trenches | found: a dry ditch, never filled with water (2021, pp. 374, 382; 1976, p. 97) |
| Bank of earth | 3 ("heaps of earth", "banks of earth", "ridges of earth") | none; "a series of low mounds" lines the moat's inner bank, "the remains of structures" | found: an inner embankment of earth and rubble thrown up from the ditch, along its inner edge only, finished "with retaining walls and facings" (2021, pp. 375-376; 1976, p. 97) |
| Timbers | 4 | 1: a sample of the wood used in a building | proposed, not found: Armillas (1951) suggested a wooden palisade; Webster writes of defenders "possibly screened by a palisade" and of finishing the embankment with "possibly a palisade"; no remains reported (1976, pp. 96-97; 2021, pp. 374, 384) |
| Pickets or palisade | 1 | none | proposed, not found, as for timbers; or "some sort of screen or hedge of thorny vegetation atop the embankment" (2021, p. 384; 1976, p. 97) |
| Towers | 1 | 10: masonry towers on temples | absent: lookouts would have stood "on tall buildings such as Structure I", a temple; no "projecting bastions" (1976, p. 96); the towers are the later Río Bec temples (2021, p. 390) |
| Gates, walls of earth, breastworks | none | none | not reported; causeways of solid rock, left in place when the ditch was dug, cross it (p. 382) |

So the 1943 description gives Becan one of the five features, the ditch. Excavation gives it two:
the ditch and the earth bank thrown up from it. That is the core of the book's description: "they
had cast up dirt round about to shield them" (Alma 49:2 in today's numbering), and "heaps of earth
round about". The book then puts "a work of timbers built up to the height of a man" on the bank,
with "a frame of pickets" on the timbers, and towers above. At Becan a palisade was proposed but not
found: Webster himself says only "possibly", and the bank was faced with retaining walls of stone,
not timber. His summary names two parts: "the earthworks at Becan are seen as finished
fortifications of the dry-ditch and parapet type" (1976, p. 97). There were no towers; lookouts
would have used the tall temple buildings (p. 96). So Becan as excavated matches 2 of the 5
features, the ditch and the bank.[[ref:data/lab/setting/warfare/becan_excavated.json]]

The date matters as much as the shape. Webster and Ball date the earthwork to the end of the Late
Preclassic, about AD 100 to 200 by Ball's pottery sequence, and no later than about AD 350, when
floors were laid on top of the embankment. They also report signs that Becan was attacked about AD
440 to 460 (pp. 374-375).[[ref:data/lab/setting/warfare/becan_excavated.json]] By the book's own dates, Moroni's fortifications fall about 72 BC
and the Nephite wars end about AD 385. So Becan's earthwork is about two centuries later than the
book's fortification chapter but inside the book's span of Nephite history, and it shows that Maya
cities were walled with earth in that era. Before the excavation, Thompson and Pollock had placed
the earthwork, like serious Maya warfare in general, at the very end of the Classic period, after
AD 800 (pp. 373, 375).

Its purpose is still argued. Others have read the earthwork as a water-filled moat, a reservoir, a
flood barrier, a social boundary or a huge borrow pit, and some have dated it to the Terminal
Classic. Webster and Ball answer each and hold that it was "a dry ditch and embankment
fortification pure and simple" (pp. 377, 379, 382).[[ref:data/lab/setting/warfare/becan_excavated.json]] This is the authors' own case for their
reading.

The rest of the volume is the same. Of its 28 site chapters, 20 have a passage with three or more
fortification words, but in every one those words are "wall", "mound" and "tower" in descriptions of
buildings.[[ref:data/lab/setting/warfare/result_becan.json]] Their own summary says so: "Very few
lowland Maya cities show any special defense construction." They list what there is. Oxpemul and
Rio Bec Group V stand on levelled hilltops. A stone wall 200 metres long closes part of Calakmul.
Becan has its moat. They conclude that "fortifications or natural defense protection was given
little consideration." La Muralla, "the wall", is named for a decorated wall on a building.

Each reading can use this. On the Mesoamerican reading Becan is the point: a city ringed by a dry
ditch with an earth bank inside it, built in the Preclassic, inside the book's period, centuries
earlier than scholars had once placed such works. That is the book's ditch and bank,
in the right part of the world and close to the right centuries, though nobody in 1830 could have
known it. On a nineteenth-century reading the point is what Becan lacks and where else the cluster
is found: the timbers, pickets and towers are what the Ohio and New York surveys reported, and at
Becan they are a "possibly" at most, in the excavator's own words. A ditch with an earth bank is
also what the Ohio surveys describe, so the two features Becan shows do not by themselves point to
one setting.

**A native war text.** Four more native texts were added to the native group: Christenson's
*Popol Vuh*, Roys's *Chumayel*, the *Codex Ramirez* (1884) and the *History of the Mexicans as Told
by their Paintings* (1883). The group still does not form. Only the *Annals of the Cakchiquels*
has the 5,000 words of war passages a text needs; the *Popol Vuh*, 40,800 words of translation, has
1,000, and the others 500 to 3,000.[[ref:data/lab/setting/warfare/result_round2.json]] The native texts we hold are short, and little of them is
war.

**The seasons, by rule.** Sorenson's months are mostly his own inferences. The book itself names a
month ("in the twelfth month") only twelve times, nine of them inside war passages: months I (2), II
(3), VI (2), VII (1) and XI (1). Six of the nine fall in Sorenson's dry season. Nine is too few to
tell a season from chance: against an even spread, p = 0.15, and the war months do not differ from
the months the book names elsewhere (p = 0.56). Counting a month once per chapter gives the same
answer (7 months, p = 0.50).[[ref:data/lab/setting/warfare/result_round2.json]]

<!-- fig:bom115_seasons -->

So the seasonal pattern lives in Sorenson's assignments, not in the months the text states. A
reader who accepts his inferences gets his dry season; the text alone cannot confirm it or rule it
out. And whether month I falls in late December, as his table assumes, is a further assumption.

**The library passages nearest the fortification chapters.** The last check asks the library
directly. I cut the book's 507-word fortification stretch (Alma, 1830 chapters 21 and 22) into four
passages and searched the 278,728 works of the library's search set by meaning for the 100 passages
nearest each. Copies of the Book of Mormon itself were left out; on the first run they filled 353 of
the 374 places. The search was first checked on Haywood's own five-feature stretch (1823): all 15 of
its passages found Haywood's book in their top five.[[ref:data/lab/setting/warfare/result_round2.json]]

| Nearest works (best passage) | Printed | Score |
| --- | --- | --- |
| Malcomson, a sermon preached 14 July 1794 | 1795 | 0.83 |
| Stackhouse, *A History of the Holy Bible* | 1817 | 0.82 |
| Doddridge, *Works* | 1804 | 0.82 |
| Josephus, *Genuine Works* (Whiston) | 1794 | 0.82 |
| Josephus, *Whole Genuine Works* | 1817 | 0.82 |

The 400 nearest passages come from 368 works. Their neighbours are the Bible, Josephus, Bible
histories and sermons: sieges of walled cities. Of the 368 works, 12 have titles naming
antiquities, aborigines, mounds or Indians, and none of them is among the 40 nearest passages. 93
percent were printed before 1830, most in the 1810s and 1820s (77 and 105 passages), but the library
itself is heaviest in those decades, so the dates show where the library is thick more than where
the passage comes from.[[ref:data/lab/setting/warfare/result_round2.json]]

**Army sizes.** The typical army in the Book of Mormon is 6,000 men: large round thousands, from
eleven figures. The typical figure is 1,000 in the Bible and Josephus, 700 in the mound-builder
writing, 500 in the American wars and 200 in the conquest of Mexico. Spalding's novel, from twenty
figures, has a typical army of 10,000.

**What it means, and what it doesn't.** The book's wars are not the American wars of its own day,
and a Bible-style account of those wars does not look like it. Beyond that, its war vocabulary is
about equally close to the Bible, the mound-builder writing and the conquest of Mexico, so the main
test does not choose among the settings its readers propose.

The fortifications pull two ways. The five features Vogel listed come together in the book more
tightly than anywhere else, and the nearest after it are surveys of real earthworks in New York and
Ohio, all printed after 1830; the one survey from before, Atwater's, has four of the five. That fits
Vogel's reading, and the Heartland reading, which takes the same earthworks as Nephite. But the
book's fortification language as a whole, on an exploratory design, is far from the surveys and
nearest the conquest histories and the Bible: walled towns with towers and gates. That fits a
Mesoamerican or an Old World reading, and also a writer of the 1820s who knew his Bible and the
histories of Cortés. Searched by meaning, the library's nearest passages are the Bible's and
Josephus's sieges, not descriptions of mounds. Becan has the ditch in its first description, and
the ditch and the earth bank as excavated, built in the Late Preclassic: 2 of the 5 features. The
palisade was proposed but not found, and there were no towers. Adding the 1943 survey to the Maya group leaves every
number above where it was. Sorenson's seasons rest on his inferred months; the months the book names are
too few to show a season. All of this is words, not how anyone fought.

One limit stays: no native war text of real size exists in English that is held or free; the
native texts are short, and little of them is war.

### The inventory of things (BOM-111)

**The claim.** Every book set somewhere names the things of that place: its animals, crops,
metals, tools, buildings and clothes. In 1973 the Maya archaeologist Michael Coe ("Mormons and
Archaeology: An Outside View", *Dialogue*) listed things in the Book of Mormon that did not exist
in the ancient Americas: horses, chariots, wheat, barley, cattle and metal working. John Sorenson
(*An Ancient American Setting*, 1985; *Mormon's Codex*, 2013) answered that the book fits
Mesoamerica once its words are read the way a translator would have used them. Both sides argue
item by item.

**The logic.** A writer describes the world he knows or the world he has read about. If the book
was written in the 1820s by someone steeped in the King James Bible, its things should be the
Bible's things, perhaps with some of the America its author knew. If it is a translation of a
record kept in ancient America, its things should be that world's things, though perhaps under
familiar English names. One item proves little either way; a horse can always be argued about. A
whole inventory, measured against each world's own books, is harder to argue around.

**What each reading expects.** On the nineteenth-century reading, the inventory should sit near
the Bible's, and it might carry some of what Americans of the 1820s wrote about Indians: maize,
tobacco, canoes, wigwams.

On the believing reading it depends on the setting and on the translation. On the Mesoamerican
view the things are Mesoamerican, and if the translation used familiar Old World names for
unfamiliar things (as Sorenson and others read "horse" for a deer or tapir, and "sword" for
an obsidian-edged club), the English could look Old World while the things were not. That is a
"loose" view of the translation, in which the English is the translator's. On a "tight" view, in
which the English wording itself was given, the same question arises: whether the given words name
the Old World things or familiar stand-ins. On the Heartland view the things are those of eastern
North America, which had New World things of its own: turkey, squash and tobacco among them. So on every believing view, things found only in the Americas would be
expected somewhere in a long record of life there, unless every one of them was renamed.

**Their way first.** Coe's is a short list, not a method; what can be said is whether the words
are in the book, and they are. Sorenson's item-by-item correspondences are in his two books, which
are not among the sources here, so his reading of particular words is not scored item by item. The
stand-in test below asks the general form of his argument.

**What I did.** Every item was put on one footing. A model wrote, from its own knowledge, a list of
1,980 things in six kinds: animals, plants and foods, metals and materials, tools and weapons,
buildings, clothing. It covers the Bible's world, Mexico and Central America, and North America.
Each item was counted in each text, rare things weighted more, and I asked which of four worlds
the Book of Mormon's inventory is closest to: the Bible and Josephus; Mesoamerica (native texts in
English and the Spanish chronicles); American writing of the 1810s and 1820s about Indians and
antiquities; and ordinary English books printed from 1790 to 1830. "Corn", which in King James English
means any grain, was counted apart.

**The check.** Each comparison text, held out in turn, had to land in its own world: at least 75
percent overall and at least half in each world. It passed: 154 of 173 (89 percent). Every
Mesoamerican and every Bible-world text landed home. *The Late War* went to the American world,
Josephus to the Bible's. Cut into 5,000-word pieces, 79 percent landed home.

One part of the check failed, and it shows a limit of the comparison. A Mesoamerican profile built
only from native texts does not recognise the Spanish chronicles: 0 of 3. Built from the
chronicles, it takes in all five native texts. The native texts are full of feathers, flowers,
maize, birds and flutes. The chronicles are full of horses, ships, swords, artillery and gold. So
"Mesoamerica" here partly means how Spaniards and their translators wrote about it, and a
Mesoamerican verdict depends on which kind of text it is built from.

Many of the book's commonest items turned out not to be things in the story at all: church, seed,
fruit, flesh, wax. So two further runs were added after the first count: one leaving out the
book's 20 most frequent items everywhere, and one leaving out 16 words whose main sense is not the
thing. Both still put the book with the Bible (0.48 and 0.51).

**The result.**[[ref:data/lab/setting/inventory/result.json]]

| World | How close the Book of Mormon's inventory is (1.0 = identical) |
| --- | --- |
| Bible and Josephus | 0.50 |
| Ordinary English books of the period | 0.40 |
| American writing about Indians and antiquities | 0.27 |
| Mesoamerica (native texts and Spanish chronicles) | 0.17 |

<!-- fig:bom111_worlds -->

The Bible's world, clearly: closest in at least 99.8 percent of resamples, with and without the
chapters that quote the Bible. Ten of the book's twelve large pieces land there, one with the
American writing, one with ordinary books, and none with Mesoamerica. By kind of thing the lead is
clear for plants and foods, buildings and clothing, and not clear for animals, metals, or tools and
weapons.

The plainest number is the count of things that existed only in the Americas before Columbus:
maize, cacao, turkey, jaguar, jade, obsidian, maguey, tobacco, squash and the like.

| Texts | New World things per 10,000 words |
| --- | --- |
| Native Mesoamerican texts and Spanish chronicles | 4.6 to 49 |
| American writing about Indians | 0.5 to 9.5 |
| Bible and Josephus | 0 to 0.13 |
| Book of Mormon | 0 |

<!-- fig:bom111_newworld -->

**A translator's word choices.** Could familiar names explain the gap? A translator might write
"sword" for an obsidian-edged club or "corn" for maize. I measured what the real translators of
Bernal Díaz, Clavigero and the native texts did. When they used an Old World word for a thing, they
seldom flagged it as standing for something else ("a kind of sword which they call..."): 4 percent
of the time in the chronicles and 10 percent in the native texts, against 2 to 4 percent in books
with nothing to translate. The Old World words in the chronicles mostly mean the real Old World
things: Bernal Díaz's horses are horses.

Then the direct test. I removed from the Book of Mormon every word a translator might have used as
a stand-in (sword, wine, brass and seventeen others, 10 percent of its item words). Each closeness
figure moves by one or two hundredths, and the order does not change. Mesoamerica moves slightly
further away, not closer.

**What is missing.** Eighteen things appear in at least three quarters of the Mesoamerican texts,
often enough that their absence means something, and are nowhere in the book: birds, feathers,
maize, flowers, drums, flutes, deer and maguey among them. But 35 things common in the Bible texts
are missing too (fortress, oil, lamp, camel, incense), so the book is not simply the Bible's
inventory either. And five words name things no one can classify: cureloms, cumoms, neas, sheum
and ziff.

**A published list: Kirchhoff's.** The item list above came from a model's knowledge. A published
list is better evidence, and there is a classic one. In 1943 Paul Kirchhoff defined Mesoamerica by
its traits: a first group typical of Mesoamerica, a second shared with other parts of the
Americas, and a third known by its absence. I keyed every element he prints, 91 in all, in his
Spanish. Two models then read each one, blind to each other (simulated judging by an AI model,
Sonnet and then Opus): is it a material thing, and what English words name it? They agreed on all
91 (kappa 1.0): 60 are things, from the planting stick (*coa*) and the *chinampa* to cacao,
pyrite mirrors, the obsidian-edged sword and the ball court. The rest are practices: the
260-day count, self-sacrifice, merchants who are also spies. On the Mesoamerican reading these are the things the record's
people had, and a translator would have given them some English name; the models were asked for
exactly those names ("obsidian sword", "cotton armour", "chocolate", "steam bath").[[ref:data/lab/setting/inventory/result_more.json]]

Kirchhoff's list is not built to place a text among four worlds, and it did not. Held out in turn,
68 percent of the comparison texts landed in their own world, against the bar of 75; ordinary
English books of the period drifted to the Bible's world or Mexico, because a list of Mesoamerican
traits gives them almost nothing to go on. So the book was not placed with it. The plain count
still works:[[ref:data/lab/setting/inventory/result_more.json]]

| Texts | Kirchhoff's first group, per 10,000 words | His other two groups |
| --- | --- | --- |
| Native Mesoamerican texts (5) | 7.0 to 19.3 | 2.1 to 28.9 |
| Spanish chronicles (3) | 2.3 to 6.6 | 5.8 to 14.4 |
| Landa (Gates 1937) | 8.7 | 27.0 |
| American writing about Indians (10) | 0.58 to 10.7 | 2.2 to 9.5 |
| Bible and Josephus (5) | 0.22 to 1.5 | 1.2 to 3.4 |
| **Book of Mormon** | **0.78** | **0.97** |

The book's 21 mentions of Kirchhoff's typical things are all of one kind: 13 shields and 8 mentions of copper.
Those are the models' English for his "shields with two handles" and "copper tubes for drilling
stone", and the same plain words (shield, copper, quail, paper) give the Bible its count. Kept to the words both models gave,
only the shields remain. On a published list, as on the model's, the book sits with the Bible and
Josephus, below every Mesoamerican text and below Landa.

<!-- fig:bom111_kirchhoff -->

**Landa: a third kind of Mesoamerican text.** The native texts and the conquest chronicles named
different things. Diego de Landa's account of Yucatán (written about 1566; William Gates's
translation of 1937, 47,437 words without Gates's notes) is a third kind: a Spanish friar
describing the Maya at length, their fields, houses, feasts and books. Held out of every world, it
lands in Mesoamerica (0.44, against 0.30 for ordinary books and 0.19 for the Bible), in
99.4 percent of resamples and in 8 of its 9 pieces. It names 23.0 New World things per
10,000 words: inside the native texts' range (15 to 49) and above every chronicle (4.6 to
14).[[ref:data/lab/setting/inventory/result_more.json]]

Landa also sits between the two kinds the check found. A Mesoamerican profile built from Landa alone
recognises all five native texts, though none of the three chronicles, which go to ordinary
books. Profiles built from the native texts alone, or from the chronicles alone, both place Landa
in Mesoamerica. So Landa sits between the two kinds, nearer the native texts. Adding him to the
Mesoamerican world does not move the book: Bible 0.50, Mesoamerica 0.18.[[ref:data/lab/setting/inventory/result_more.json]]

Tozzer's 1941 edition of Landa was read too, but its translation is printed among about a
thousand notes, and the rule meant to drop them kept three times as many words as Gates's
translation of the same text. It was not used.

**Which of the book's things are things?** Many of the book's item words are not things in its
own world. The fruit of the tree of life is in Lehi's dream. The vineyard is Zenos's allegory. The
Lamb is the Lamb of God. On every reading, words like these say nothing about what the people
had; what is left after they go should say more. If the book is an ancient record, what is left
might fit the setting better. If it was written in the 1820s, it should stay the Bible's.

So a model went through every item word in the book, 3,901 of them, passage by passage, and gave
each the first of BOM-137's six uses that applies (simulated judging by an AI model, Sonnet): in a
note, quoted from another book, in a vision or prophecy, a figure of speech, a name, or a thing
the story's own people have, use, make or meet.[[ref:data/lab/setting/inventory/result_more.json]]

| Use | Item words | Share |
| --- | --- | --- |
| A thing the people have or use | 2,119 | 54% |
| Quoted (mostly Isaiah and Zenos) | 701 | 18% |
| In a vision or prophecy | 644 | 17% |
| A figure of speech | 382 | 10% |
| A name ("the house of Israel") | 55 | 1% |
| An editor's note | 0 | 0% |

Side by side, the words that change most, and the commonest that do not:

| Word | In the book | Read as a thing |
| --- | --- | --- |
| vineyard | 104 | 1 |
| lamb | 79 | 1 |
| tree | 133 | 6 |
| fruit | 169 | 12 |
| house | 236 | 62 |
| city | 387 | 348 |
| church | 258 | 212 |
| sword | 157 | 124 |

A second model (Opus) read 400 of the item words again, blind to the first reading. The two
agreed at kappa 0.92 on the six uses and 0.96 on "thing or not", against a bar of 0.6. The
composed check from BOM-137, 48 made-up items with known uses, went less well: 44 of 48 right,
but only 4 of the 8 names. The model called "Cumorah", "Nephites", "Philadelphians" and
"Mississippi" things. That misses the bar of 6 of 8 for every use, so this reading did not pass
its own check, and the figure below rests on it. The misses all lean toward "thing", so if
anything too much is kept.[[ref:data/lab/setting/inventory/result_more.json]]

Counting only the things, the book is still closest to the Bible and Josephus: 0.39, against 0.32
for ordinary books, 0.25 for the American writing and 0.17 for Mesoamerica. The Bible comes first
in 96.5 percent of resamples of the item list, and in 8 of the book's 12 pieces. The comparison
texts were not sorted. Their own vineyards and lambs still count, which pulls the Bible's profile
away from a sorted book, and the book lands there anyway. Nothing New World appears among the
things either, because none appeared at all.[[ref:data/lab/setting/inventory/result_more.json]]

**What it means, and what it doesn't.** The book's vocabulary of things is the Bible's, with no
New World items at all, and a translator's habit of renaming does not close the gap. That is Coe's
point, held up across about 2,000 items instead of six, and it holds for a North American setting
as much as a Mesoamerican one: the book names no maize, tobacco or turkey either. It is also unlike
the American writing of its own day about Indians, which names such things often. What the test
does not show is what the people in the story had. A word is not a thing, and this compares
vocabularies, not archaeology. A book written in Bible style has its own reason to use the Bible's
nouns, whatever its source, and on a translation that followed Bible usage throughout, the
stand-in test would not catch it. A published list (Kirchhoff's) gives the same picture as the model's,
though it cannot place texts on its own. Landa, a third kind of Mesoamerican text, lands in
Mesoamerica and leaves the book where it was. Taking out the book's visions, quotations and
figures leaves it with the Bible too, on a sorting that a second model confirmed but that missed
part of its composed check. Only eight texts stand for Mesoamerica, nine with Landa, and they still split by kind.

### Do the speakers have their own voices? (BOM-121)

**The claim.** The Book of Mormon presents itself as the work of many writers and speakers:
Nephi, Jacob, Alma, Mormon, Moroni and others. The claim is that they really do write
differently, in the small common words ("and", "of", "unto", "that") that nobody chooses on
purpose, and that they differ more than one author's characters normally do. The older form is
Larsen, Rencher and Layton's "wordprint" study of 1980 (*BYU Studies* 20/3). The newer one is by
Fields, Bassist and Roper, about 2021, as reported by Scripture Central: 28 distinct voices, and a
spread among them more than twice the average of eight novels by Austen, Cooper, Dickens and
Twain.

**The logic.** These small words are habits. A writer can change his subject, his plot and his
vocabulary at will, but his rate of "and" and "of" moves much less. So if one person wrote every
speech in the book, the speeches should share his habits, and their spread should look like a
novelist's characters. If many people wrote them, the spread should look like many authors.

**What each reading expects.** For Latter-day Saints, the speakers are real ancient people whose
words were translated. If the translation kept close to each writer's words (the "tight" view),
their habits could come through, and the speakers would differ. If Joseph Smith put revealed
ideas into his own English (the "loose" view), his habits would sit over all of them, and the
speakers would differ less. The book also says that Mormon abridged most of it, so many voices
passed through one editor's hand even on the believing reading.

For readers who take the book as written in the 1820s, one person wrote every voice. The speakers
should then differ about as much as one author's characters do, or as much as one author's
writing changes when he moves from story to sermon to prophecy.

So the test asks two things. Do the speakers differ more than one author's characters? And if they
do, is the difference about who is speaking, or about what kind of passage it is?

**Their way first.** The first study reproduced Larsen's (BOM-22): with the speakers relabelled,
17 speakers differ, with odds against chance as extreme as theirs. The newer claim cannot be
rerun: its titles, word list and values are not published. What follows tests the same claim by
a stated method; it does not reproduce that paper.

**What I added.** The question that matters is what one author writing many characters produces.
Plays are the first place to look: in a play every speech carries its speaker's name. (Novels told
in letters, where every letter carries its writer's name, come further down.) So the comparison is 354 plays printed
between 1660 and 1700, from the Text Creation Partnership.

A "voice" is a stretch of one speaker's words. The "spread" of five voices is how far apart they
sit on the 150 most common words, averaged over every pair (Burrows's Delta, the usual distance in
authorship work). The Book of Mormon's five largest speakers, Mormon, Nephi, Alma, Moroni and the
Lord, as labelled in the first study and checked against Larsen's word counts, are compared with
five characters from one play, five leads from five plays by one playwright, and five leads by
five different playwrights.

**The check.** Before the book was scored, the measure had to tell five different playwrights
from one playwright's five leads: the many-author set had to come out wider at least 70 percent
of the time across all plays, and 60 percent in comedies. Two ways of measuring spread were set
in advance: the average distance between voices, and the "volume" the voices fill, which is how
the newer study describes its own measure.

**What failed, and what changed.** At the planned length, 1,000 words a voice, the average
distance missed: 65 percent against the 70 percent bar on all plays. The volume measure missed
everywhere (64 and 58 percent at 2,000 words). So the book was not scored at 1,000 words.

A thousand words is short for this kind of measure: there are too few uses of each common word to
pin a habit down. So the voice length was raised to 2,000 words, tested on the plays only, with
the book untouched. At 2,000 words the average distance passed, narrowly: 71 percent on all plays,
68 percent in comedies. Longer voices were not an option: only five plays have five speakers with
3,000 words each. The volume measure never passed and is not used. Even passing, this is a weak
instrument: it puts five authors above one author 71 times in 100.

**The result.**[[ref:data/lab/reruns/voice_diversity/result.json]]

| Five voices taken from | Spread |
| --- | --- |
| One play (one author's characters) | 0.72 |
| The leads of five plays by one author | 0.79 |
| The leads of five plays by five authors | 0.84 |
| **The Book of Mormon's five largest speakers** | **1.07** |

The book's speakers are further apart than one playwright's characters in 99 percent of draws,
and further apart than five different playwrights. By the rule set in advance, that is "beyond".
It holds with King James phrases taken out (1.09). Taken alone, that would look like the claim
confirmed.

The next table is the control that decides what it means. It measures the same spread on stretches
chosen with no regard to who is speaking.

| Five voices taken from | Spread |
| --- | --- |
| Random 2,000-word stretches of the Book of Mormon, speakers ignored | 0.99 |
| Random stretches of one play, speakers ignored | 0.67 |
| Random stretches of Joseph Smith's other dictations | 0.80 |
| Four Bible-style books of 1811 to 1822, by four different people | 0.97 |
| One writer in two kinds of writing (six writers, Joseph Smith among them) | 0.94 to 1.16 |

<!-- fig:bom121_spread -->

Any five stretches of the book are almost as far apart as its five speakers. Knowing who is
speaking adds 8 percent. The book is a varied book: sermon, war story, letter, prophecy, quoted
scripture. And a spread of about 1.0 is what one person produces by changing the kind of writing.
Joseph Smith's own letters set against his revelations come out at 0.97. The English prophets
Joanna Southcott and John Wroe, each in two kinds of writing, come out at 1.13 and 1.15.

**Who is speaking, or which part of the book?** The control above says random stretches of the book
are nearly as far apart as its speakers. That leaves the question open: is the spread about the
speaker or about the passage? A narrator who appears in several parts of the book can split the two.
Mormon narrates Mosiah, Alma, Helaman, 3 Nephi and his own book, and his letters and sermon are in
Moroni. If the voice belongs to the speaker, Mormon in Helaman should be closer to Mormon in his own
book than to Samuel the Lamanite in Helaman. If it belongs to the part, the reverse.

So the book was cut into cells: one speaker in one of its books, wherever the cell has 2,000 words.
There are 26. Every pair of cells is measured the same way as before, and the pairs fall into three
kinds: the same speaker in different parts, different speakers in the same part, and different in
both.[[ref:data/lab/reruns/voice_diversity/who_where.json]]

First the check, set in advance. Isaiah's chapters in 2 Nephi are King James text, another hand on
every reading of the book. So Isaiah in 2 Nephi had to come out further from Nephi in 2 Nephi than
Nephi in 1 Nephi is from Nephi in 2 Nephi, in at least 90 percent of draws. It did in 38 percent.
Nephi in 2 Nephi sits closer to the Isaiah he quotes and explains (0.92) than to his own narration in
1 Nephi (0.98).[[ref:data/lab/reruns/voice_diversity/who_where.json]] The instrument cannot see a
known different hand when it shares a part with the speaker. By the rule set in advance, the
comparison below is reported and not read as an answer.

| Pairs of cells | Pairs | Median distance |
| --- | --- | --- |
| Same speaker, different parts | 18 | 0.95 |
| Different speakers, same part | 33 | 0.99 |
| Different in both | 274 | 1.09 |
| Mormon in Helaman and Mormon in Mormon | 1 | 0.86 |
| Mormon in Helaman and Samuel the Lamanite in Helaman | 1 | 1.15 |

Taken at face value, a different speaker in the same part is further away than the same speaker in
another part 56 percent of the time (58 without Isaiah), close to a coin toss. For comparison, the six
writers of the two-voices test (BOM-105), each in a prophetic and an ordinary kind of writing, give
64 percent: another writer in the same kind of writing is further away than the same writer in the
other kind, a little more often than not.[[ref:data/lab/reruns/voice_diversity/who_where.json]]
Mormon is the clearest case: his narration in five books sits together (0.80 to 0.97), and further
from the other speakers in those books (median 1.17). His letters and sermon in Moroni sit apart from
his narration (1.13 to 1.32), as far as from other speakers. With King James phrases taken out, the
share is 62 percent.

**Novels told in letters.** Plays are dialogue, often in verse. A closer comparison is prose in which
one author writes as several people: the novel told in letters, where every letter carries its
writer's name in the heading or the signature. Eight such novels, one author each, came from Project
Gutenberg: Richardson's *Clarissa* (1748), Gunning's *Barford Abbey* (1768), Brooke's *Emily
Montague* (1769), Smollett's *Humphry Clinker* (1771), Burney's *Evelina* (1778), Brown's *The Power
of Sympathy* (1789), Austen's *Lady Susan* (about 1794) and Foster's *The Coquette* (1797). Each
letter went to its writer by a written rule, with no guessing: a letter that names no writer was left
out. Between 82 and 100 percent of each novel's letter text found its writer.[[ref:data/lab/reruns/voice_diversity/letters.json]]

The check came first: the leading letter-writers of different novels, by different authors, had to
be further apart than one novel's writers in at least 70 percent of draws. They were, 87 percent of
the time with three writers and 88 with five. This instrument does better on letters than on plays
(71).[[ref:data/lab/reruns/voice_diversity/letters.json]]

| Five voices taken from | Spread | Random stretches of the same text | Writers above stretches |
| --- | --- | --- | --- |
| *Humphry Clinker* (Jery, Matt Bramble, Lydia, Win, Tabitha) | 0.79 | 0.72 | 10% |
| *The Coquette* (Eliza, Julia, Sanford, Boyer, Lucy) | 0.73 | 0.68 | 8% |
| *Emily Montague* (Ed Rivers, Arabella, Emily, William Fermor, Temple) | 0.81 | 0.75 | 8% |
| *Clarissa* (Lovelace, Clarissa, Belford, Anna Howe, Morden) | 0.86 | 0.83 | 4% |
| *Barford Abbey* (Miss Warley, Molesworth, Risby, Darcey, Miss Delves) | 0.71 | 0.69 | 3% |
| **The Book of Mormon's five largest speakers** | **1.07** | **1.00** | **7%** |
| Leads of five novels by five authors | 0.88 | | |

The book's speakers are further apart than any novelist's letter-writers, and further apart than the
leads of five novels by five different authors. But any stretches of the book are further apart too
(1.00, against 0.68 to 0.83 for the novels). Set against its own stretches, knowing who is speaking
adds 7 percent in the book. In the novels it adds 3 to 10 percent: Smollett's five letter-writers,
built as comic voices with their own spellings, add more than the book's five.[[ref:data/lab/reruns/voice_diversity/letters.json]]

With three voices the order changes. The book's three largest speakers (Mormon, Nephi, Alma) add 10
percent over its stretches; the three leading writers of seven novels add 2 to 6 percent. So the
book's largest speakers stand further apart than any novelist's main letter-writers, while its five
largest, taken together, do not.[[ref:data/lab/reruns/voice_diversity/letters.json]]

**Two other instruments.** Small common words are one way to measure a voice. The main study had two
more, and both were run on the same sets: its two style encoders (models trained to place passages by
the same author near each other; nothing was retrained here), and author models (a copy of the
study's small language model tuned on each voice, then asked how well it predicts the others). Each
had to pass the same check on the plays before the book was scored.[[ref:data/lab/reruns/voice_diversity/encoders.json]][[ref:data/lab/reruns/voice_diversity/author_models.json]]

The encoders passed: five different playwrights spread wider than one playwright's five leads 73
and 72 percent of the time (the bar was 70). The author models needed more text per voice than most
play characters have, so only two plays could give five voices; with three voices, eleven plays could,
and that version passed (74 percent; 63 in comedies against a bar of 60). The five-voice version
missed, because too few comedies qualified, and the book was not scored on it.[[ref:data/lab/reruns/voice_diversity/author_models.json]]

| The book's largest speakers, against one playwright's sets | Verdict | Share of one playwright's characters below the book | Share of one playwright's leads below the book |
| --- | --- | --- | --- |
| Small common words (the result above) | beyond | 99% | 100% |
| BOM-30's style encoder, five voices | within the range | 90% | 54% |
| The second style encoder, five voices | within the range | 87% | 34% |
| Author models, three voices | within the range | 73% | 12% |

On the two other instruments the book's speakers are no further apart than one playwright's leading
characters across his plays. The "beyond" result belongs to the small common words.[[ref:data/lab/reruns/voice_diversity/encoders.json]][[ref:data/lab/reruns/voice_diversity/author_models.json]]
Set against the book's own random stretches, the speakers come out at 1.08 times the stretches on
BOM-30's encoder and 0.83 on the second, where knowing the speaker brings the passages closer, not
further apart. On the novels, the encoders separate different authors almost perfectly (99.7 to 100
percent), and the book's ratio (0.82 to 0.99) falls among the novels' (0.68 to 1.84).[[ref:data/lab/reruns/voice_diversity/encoders.json]]

The Isaiah check of the who-or-where comparison failed on small common words. The second encoder
passes it in every draw, and the author models pass it too (Isaiah in 2 Nephi is 0.28 from Nephi in 2
Nephi; Nephi in 1 Nephi is 0.006). On the second encoder a different speaker in the same part is
further away than the same speaker in another part 59 percent of the time; on the author models, 56
percent, from only 16 pairs. That leans toward the speaker mattering more than the part, but not by
much. Mormon in Helaman, on the second encoder, sits nearer Samuel the Lamanite (0.25) than his own
narration in Mormon (0.30).[[ref:data/lab/reruns/voice_diversity/encoders.json]][[ref:data/lab/reruns/voice_diversity/author_models.json]]
BOM-30's encoder misses the Isaiah check (86 percent against 90).

**A second labelling.** Every number above rests on one model's reading of who speaks each stretch
of the book, checked against Larsen's word counts. Hilton (1990, *BYU Studies* 30/3) used another
labelling, the line headers of the FARMS critical text (author and literary form), but his paper does
not print which passages he took, and that text is not held. So a second model (Opus; the first was
Sonnet) labelled the whole book again, blind to the first, with the same instructions and the same
15-word units. This is simulated labelling by an AI model, not a person's reading. It agreed with the
first on 94 percent of 18,051 units (Cohen's kappa 0.93).[[ref:data/lab/reruns/voice_diversity/second_labelling.json]]

On the second labelling the five largest speakers are Mormon, Nephi, Alma, Moroni and Jesus (the Lord
drops to sixth). Their spread is 1.09, against 1.07 on the first labelling, which this run reproduced
exactly. It is "beyond" one playwright's characters, as before.[[ref:data/lab/reruns/voice_diversity/second_labelling.json]]
The who-or-where comparison on the second labelling misses its Isaiah check again (42 percent against
90), and its pair kinds come out as before: a different speaker in the same part is further away than
the same speaker in another part 54 percent of the time.[[ref:data/lab/reruns/voice_diversity/who_where_second.json]]

**Hilton's design.** Hilton compared three 5,000-word texts of Nephi with three of Alma: the six
distances within each speaker against the nine between them. He found Nephi and Alma as far apart as
two different control authors. The same design was run here, with the three texts spread evenly
through each speaker's words, and once more on a control he did not have: one narrator in two parts,
Mormon in the book of Alma against Mormon elsewhere.[[ref:data/lab/reruns/voice_diversity/second_labelling.json]]

| Three texts of 5,000 words each | Between pairs further apart than within pairs |
| --- | --- |
| Nephi against Alma, first labelling | 89% |
| Nephi against Alma, second labelling | 89% |
| Mormon in Alma against Mormon elsewhere, first labelling | 57% |
| Mormon in Alma against Mormon elsewhere, second labelling | 67% |

Nephi and Alma do separate, on both labellings, more cleanly than one narrator split across two parts.
That fits Hilton's reading. It also fits the part-of-the-book reading from above, because Nephi's words
are all in 1 and 2 Nephi and Alma's are all in the book of Alma: a split by speaker is here also a split
by part, and the one-narrator control shows that a split by part alone moves the measure too, though
less.[[ref:data/lab/reruns/voice_diversity/second_labelling.json]]

**What it means, and what it doesn't.** On small common words, the book's speakers do differ more
than a playwright's characters, and that part of the claim survives a fairer comparison. But most of the difference
belongs to the book changing subject and kind, not to the speaker changing: random stretches of
the book are nearly as far apart as its named speakers. A spread this size is what one writer
produces when he moves between kinds of writing, so the test cannot tell several hands from one
hand writing in several kinds.

The added tests point the same way. In novels told in letters, knowing the writer adds 3 to 10
percent over random stretches; in the book it adds 7. On the two style encoders and on author
models, the book's speakers are within the range of one playwright's leading characters. Only the
small common words put them beyond. The test meant to split speaker from part of the book could not
see a known different hand on small common words; on the instruments that could, the speaker matters
a little more than the part, 56 to 59 times in 100. A second labelling of the speakers changes none
of this.

For the believing reading, the result neither confirms nor rules out distinct ancient writers. A
"tight" translation predicts distinct voices, and the voices are distinct, but no more than the
passages are. A "loose" translation, or Mormon's editing, would also produce this. For the
1820s-composition reading, the spread is larger than one playwright's characters, but no larger
than one writer moving between story, sermon and prophecy.

Limits of the evidence: plays are dialogue, much of it in verse, and a century and a half older
than the book; the novels told in letters are closer, but there are only eight. The book's speaker
labels are two models' labellings, checked against Larsen's counts and against each other, not a
person's. The function-word instrument only just passed its check on plays, and failed the Isaiah
check inside the book. The author models had enough text for sets of three voices, not five.

### Do its debates date to the 1820s? (BOM-103)

**The claim.** In February 1831 Alexander Campbell, a leader of the movement that became the Disciples of Christ, reviewed
the Book of Mormon in his *Millennial Harbinger*. He wrote that it decides "every error and almost
every truth discussed in N. York for the last ten years", and named twenty: infant baptism,
ordination, the trinity, regeneration, repentance, justification, the fall of man, the atonement,
transubstantiation, fasting, penance, church government, religious experience, the call to the
ministry, the general resurrection, eternal punishment, who may baptize, freemasonry, republican
government and the rights of man. Dan Vogel made a narrower form of the argument in 1993: the
book's answers on universal salvation repeat the anti-Universalist preaching of early
nineteenth-century America. The reply, from Martin Tanner and others, is that these are old
Christian questions, argued since the Reformation and before.

**The logic.** Campbell's point was not that any one question is modern. It was the mix. A book
written in western New York in the late 1820s would take up the arguments its writer heard around
him, in about the proportions he heard them. If the book's agenda matches that time and place more
closely than any other, that is a clue to when the English text was made. The reply attacks the
middle step: if every item on the list was argued in 1650 as hotly as in 1828, the match tells you
nothing about date.

**What each reading expects.** If the book was written in the 1820s, its topics should look like
the religious print of the 1820s more than like earlier print, and the few topics that were new in
that decade should show up in it. On the believing reading, the book is an ancient record, but its
writers say they wrote for a later day ("I speak unto you as if ye were present", Mormon 8:35),
and Moroni 8 is a whole letter against baptizing little children. So a book that addresses
questions alive in 1830 is what that reading expects too. Within it, a *tight* view of the
translation (the English wording given word for word) would expect little of 1820s vocabulary; a
*loose* view (ideas given, Joseph Smith putting them in his own words) would expect the wording, and
perhaps the framing, of his own time. So the test only separates the readings if it can show
something sharper than "it discusses these questions": that a mix of topics marks a decade, and
that the book's mix marks the 1820s.

**Their way first.** Campbell gave no method. He read the list off the book. His way, made
checkable: a written search rule for each of his twenty topics, a bar of 3 mentions per 100,000
words for "it is there", and the 1830 text.

Thirteen of his twenty are there. Seven are not, at that bar: infant baptism, the trinity,
regeneration, justification, transubstantiation, penance and the call to the ministry. A rate over
the whole book has a blind spot. Moroni 8 is entirely about infant baptism, but one short chapter
spread over 276,143 words falls under the bar.

**What I added.** The comparison Campbell didn't make. The same twenty rules, run on four bodies of
religious print: England in the 1640s and 1650s, print of 1740 to 1769, American print of 1770 to
1799, and American print of 1815 to 1829. The 1640s and 1650s were the years of the English Civil
War, when every one of these questions was fought over in print.

<!-- fig:bom103_campbell -->

The 1640s cover Campbell's list as fully as the 1820s do: 13 of his twenty in each. Print of the
mid-1700s covers 15, the late 1700s 11. As a list, it is not a fingerprint of the 1820s. One topic
is different. Oath-bound secret societies, which Campbell called freemasonry, come up 14.5 times
per 100,000 words in the book. No body of earlier print has more than 1.3. That fits the separate
test of "secret combinations" (BOM-123), where American newspapers' use of the phrase jumps in 1828,
in the anti-Masonic uproar that followed William Morgan's disappearance in 1826.

**Can a mix of topics date a text?** That is the stronger form of Campbell's claim, and it needs a
measuring stick that works on texts whose date is known before it is turned on the book. Three
designs were tried. Each had to pass a known-answer check first, and the Book of Mormon was scored
only if it did. None passed, and the book was never scored.

*Design one: the nearest passages, by decade.* Take the book's passages on 17 debate topics, find
the 100 nearest in meaning among 13 million passages of religious print from 1640 to 1829, and see
which decade they pile up in, corrected for how much each decade printed. The check: twenty books
from each of several decades, with at least 12 of 20 dated to within a decade of print.

| Books printed in | Dated to within a decade |
| --- | --- |
| 1650s | 7 of 20 |
| 1740s | 12 of 20 |
| 1780s | 10 of 20 |
| 1820s | 5 of 20 |
| 1780 to 1799, clean hand-typed text | 0 of 20 |

One group of five passed. The reason is the shape of the library.

<!-- fig:bom103_library -->

The 1820s hold 3.9 million religious passages; each decade from the 1710s to the 1770s holds
22,000 to 49,000. Correcting for size let the thin decades win on a handful of neighbours. Most
text in modern spelling was dated to the 1750s, and clean hand-typed text was pulled there hardest.
The 1830 text of the Book of Mormon is clean text too, so it would have landed in the 1750s
whatever it says.

*Design two: an even library.* Those two faults were fixed and nothing else. The search was
limited to 1780 to 1829, used scanned text only, and gave every decade the same number of passages,
so chance is a flat one in five. The bar went up: own or next-door decade in at least 80 percent,
own decade in at least 40.

| Books printed in | Own or next-door decade | Expected by chance |
| --- | --- | --- |
| 1780s | 8 of 20 | 8 |
| 1790s | 11 of 20 | 12 |
| 1800s | 10 of 20 | 12 |
| 1810s | 20 of 20 | 12 |
| 1820s | 18 of 20 | 8 |
| 1780 to 1809, clean hand-typed text | 3 of 20 | 10 |
| Written before 1760, reprinted 1780 to 1829 | 15 of 20 land in the 1810s | |

Everything now landed late. The 1810s and 1820s books "passed" only because all books land there,
including works written a century earlier. A reprinted sermon from 1700 would have been dated to
the 1810s, and so would the Book of Mormon, whatever its origin. Nearness in meaning follows the
shape of the library, not the date of printing.

*Design three: the mix of topics, by era.* Back to what Campbell actually claimed: the agenda, not
the individual questions. Thirty-nine topics, taken from surveys of sects written at the time
(Pagitt 1645, Edwards 1646, Hannah Adams 1801 and 1817, John Evans 1807) rather than from the book.
Six eras from 1640 to 1829 instead of decades, because the 1810s and 1820s could not be told apart.
The check was stricter: known texts placed in their own era at least 55 percent of the time in every
era (chance is about 17); old reprints must not land in the 1820s; the heresy catalogues of the
1640s must land early; and Joseph Smith's own revelations of 1828 to 1835 must land late.

It missed every bar. Known texts landed in their own era 20 to 50 percent of the time. The old
reprints no longer landed late (1 of 20, against 15 of 20 in design two), but they scattered rather
than landing in their authors' own eras. The heresy catalogues landed early 13 times in 20, short of
the 14 the bar asked. Joseph Smith's revelations, cut into four blocks, were pulled early by their
King James wording; one block of four landed where it should.

**Do the rules catch the right passages?** A topic mix is only as good as the rules that count the
topics. So for each of the 39 rules, 20 passages it caught in each of the six eras were read, 4,680
in all, and for each the question was: is this passage really about the topic? The reading was done
by an AI model, so this is simulated judging, with every answer kept. The bar, set before design
three ran, was 0.8.

<!-- fig:bom103_rules -->

Two rules reach it: regeneration (0.84) and the trinity (0.80). The typical rule is right about
half the time (0.51), in every era alike (0.43 to 0.53). The worst are the ones that sound most
specific: "revelation has ceased" 0.08, who may baptize 0.10, the state of the soul after death
0.17, and freemasonry and secret societies 0.24. In an old book, "masonry" is usually stone.

To see whether the reader was simply strict, a second model (Opus) answered 300 of the same
questions, drawn at random. It agreed on 95 percent (kappa 0.90) and said "on topic" just as often
(52 percent against 53). This second reading was added after the first answers were in. The rules
really do catch the wrong passage about half the time.

That explains the three misses. A topic share built from rules that are half noise can't place a
text in its era, whatever that era's real agenda was. It also put a question mark over the one
positive sign. The book's 14.5 per 100,000 on secret societies comes from a rule that is right a
quarter of the time in the library. So I read the book's own catches too.

**The book's own secret-society passages, read.** The rule catches 40 passages in the 1830 text.
Each went to the same model with the same question, word for word: is this passage about
freemasonry or secret societies and their oaths? A passing mention that is about something else is
no. This is simulated judging again. First a check: twelve passages I wrote for it, six about
secret bands and their oaths (a band swearing by their heads to keep their signs, a lodge
initiation, a sermon against secret combinations) and six that carry the same trigger words but are
about something else (a stonemason on Solomon's temple, Moroni's open oath on the title of liberty,
an army plundering a city in daylight, a general's secret plan of attack). The bar was 11 of 12. It
got 12.[[ref:data/lab/debates/book_secret_v3.json]]

Then the book. Twenty of the 40 are about oath-bound secret societies: Alma handing Helaman the
Jaredite plates with the warning to keep back "these secret plans of their oaths and their
covenants", the rise of Gadianton's band in Helaman, Giddianhi's letter as "governor of this secret
society of Gadianton", Akish and the Jaredite combination in Ether 8 and 9. A second model (Opus)
read the same 40 and agreed on 36 (kappa 0.80); both said yes to 18.

So the rate halves: 7.2 passages per 100,000 words instead of 14.5, or 6.5 if both models must
agree. The other 20 are not wrong in the way the library's misses were wrong. Not one is about
stone or lodgings. Nearly all name the same secret bands, in a passage about something else: a war
the robbers carry on, a judge who belongs to the band, a prophecy that the record will come forth
"in a day when the blood of saints shall cry unto the lord, because of secret combinations". A few
use "secret abominations" in a list of sins, where no society may be meant at all.

The earlier print gets the same correction, though only roughly: each body's rate times the share
of the rule's catches judged on topic in that era of the library. Print of the 1640s and 1650s and of
1740 to 1769 stay at 0 (the rule was never right there). American print of 1770 to 1799 goes from
1.3 to 0.85, print of 1815 to 1829 from 0.33 to 0.17. The book, at 7.2, is still more than eight
times the highest.

What each reading expects is the same as before. On the believing reading, the book warns its
latter-day readers about secret combinations because its writers saw them destroy two peoples
(Ether 8:21-24 says so directly). On the 1820s reading, the theme is there because Morgan's
disappearance in 1826 put oath-bound societies at the centre of every New York argument. The
reading settles a smaller question: whether the book really does dwell on the subject, or whether a
loose rule only made it look that way. It really does. Half of what the rule caught is the subject
itself, and the rest is the same subject in passing. Which reading explains it is the question
BOM-123 takes up, by the dates of the phrase in print.

**The rules, rewritten once.** This step is post hoc. The rules were rewritten after the reading
above was seen, so everything that follows from them carries that label. For each rule below the
bar I counted which of its words caught passages read as on topic and which caught passages read as
off it, and read a sample of the misses. Most misses were a passing mention: one "repent" in a
passage about something else, "paradise" for the Garden of Eden, "lodge" for a guest's room, "the
heathen" in a psalm. So each rule was rewritten once, in two ways: the words that mostly caught the
wrong passage were dropped, and the rule's own topic words must now come at least twice in the
128-word passage. Trinity and regeneration, already at the bar, were left alone. Then a fresh
sample of up to 20 catches per era for each rewritten rule was read, never a passage read before,
by the same model with the same question. That is simulated judging again: 3,884 passages, every
answer readable. Because the machine was busy, the fresh sample was drawn from 400 seeded works per
era rather than from the whole library, so a few rare rules have fewer than 120 readings (call to
the ministry 20, lay preaching 23, oaths and war 48, freemasonry 56).[[ref:data/lab/debates/precision_v4.json]]

<!-- fig:bom103_rules_v4 -->

The typical rewritten rule went from right half the time (0.50) to right 82 percent of the time.
Twenty of the 37 now reach 0.8, so with trinity and regeneration 22 of 39 rules pass. The cost is
reach: the 22 passing rules caught about 1.86 million passages in the library before and 537,000
after. Seventeen rules still miss and are dropped, among them who may baptize (0.21), revelation has
ceased (0.41), the soul after death (0.62) and four of the six topics I had picked as marks of the
1820s: temperance, missions and Bible societies, slavery and Unitarianism. Sabbath-keeping and
revivals pass. The new secret-society rule was right on all 56 passages read. In the whole library it
catches nothing before 1700, 3 passages in 1700-1769, and 1,183 after 1770.[[ref:data/lab/debates/precision_v4.json]]

**Design three again, with the rules that pass.** This rerun is post hoc too. The library was
scanned again with only the 22 rules that pass, and the known-answer check was run with every bar,
group, seed and setting as before. Only the topic list changed. It missed every bar again, and by
more than the first time.[[ref:data/lab/debates/check_v4.json]]

| Group | Bar | Rules as first written (39) | Rules that pass the reading (22) |
| --- | --- | --- | --- |
| 1640-1659 | own era at least 55%, own or next at least 80% | 45%, 55% | 20%, 45% |
| 1660-1699 | same | 40%, 75% | 40%, 65% |
| 1770-1799 | same | 20%, 70% | 10%, 50% |
| 1800-1814 | same | 50%, 80% | 15%, 25% |
| 1815-1829 | same | 35%, 75% | 30%, 45% |
| Old works reprinted 1815-1829 | at most 25% in 1815-1829; at least 50% in the author's era | 5%; 30% | 25%; 15% |
| Heresy catalogues of the 1640s | at least 70% early; none in 1815-1829 | 65%; 1 | 55%; 2 |
| Joseph Smith's revelations, 4 blocks | at least 3 in 1800-1829 | 1 | 0 |

With all 39 rewritten rules, dropped ones included, it also missed every bar.[[ref:data/lab/debates/check_v4_all.json]]
The Book of Mormon was not scored.[[ref:data/lab/debates/result_v4.json]]

So noisy rules were not what stopped design three. Rules that are right more than 80 percent of the
time place dated texts no better than rules that are right half the time, and slightly worse. The
cleaner rules also catch less, about a third as many passages, which leaves each text's mix of topics
resting on fewer passages. The likelier reason is the one the first run suggested: within a single
book, the share of its pages spent on each of a few dozen doctrines is not a mark of its date. The
eras' agendas overlap too much.

**Which side the book takes.** The design had a second part: not which questions the book raises,
but which side it takes on each, set beside the sides taken in each era's print. It was meant to run
only after Part A passed. Part A did not pass, and Part B was run anyway, at the owner's request
that every open item be done. So Part B ran without that gate, and that is post hoc.

Eight questions: infant baptism, universal salvation, free will against predestination, paid
clergy, whether revelation and spiritual gifts continue, the Trinity, church government, and kings
against judges. A model reads each passage and names its side, or NONE. Before any question was
asked I named writers whose side is on record and the works to read: Baxter and Peter Edwards for
infant baptism, Grantham, Keach and Booth against; Chauncy, Winchester and Ballou for universal
salvation, Hopkins, the younger Edwards and Cleaveland against; John Goodwin and Wesley for free
will, Owen, Coles and Jonathan Edwards for predestination; and so on for all eight, 38 works in
all. The reader had to agree with the writer's known side on at least 85 percent of up to 15
passages per work, counting NONE as a miss, and on at least 85 percent of the passages where the
writer is reporting an opponent's view. That is the hard case: a Baptist quoting the case for
infant baptism in order to answer it. Simulated judging by an AI model, 1,743 passages, every
answer readable.[[ref:data/lab/debates/partb_v4.json]]

The book's passages for each question were chosen more loosely than the library's, and this was
also fixed before any answer: the strict rules caught almost nothing in the book (none at all on
universal salvation), so its pool is every passage where a rule's key words come once, plus, for
universal salvation, every passage carrying one of Vogel's nineteen phrases (below). Up to 40 were
read per question. The eras' passages are 20 per question per era, caught by the rewritten rules.

| Question | Reader agrees with known sides (all; opponent reported) | Readable? | Book: sided answers (NONE) | Book's side | 1640-1659 print | 1815-1829 print |
| --- | --- | --- | --- | --- | --- | --- |
| Infant baptism | 0.85; 0.92 | yes | against 4 (36) | against | for, 13 to 7 | tied, 8 to 8 |
| Universal salvation | 0.94; 0.90 | yes | not all saved 30 (10) | not all saved | not all, 16 to 0 | all saved, 10 to 8 |
| Free will or predestination | 0.93; 1.00 | yes | free will 11, predestination 1 (2) | free will | predestination, 11 to 4 | predestination, 12 to 5 |
| Paid clergy | 0.88; 0.87 | yes | against 18 (21) | against | against, 13 to 5 | against, 8 to 6 |
| Revelation and gifts | 0.80; 0.78 | no | continue 26 (14) | not read | ceased, 12 to 5 | ceased, 6 to 5 |
| The Trinity | 0.97; 1.00 | yes | trinitarian 4, against 4 (10) | tied | trinitarian, 19 to 1 | trinitarian, 13 to 6 |
| Church government | 0.78; 0.79 | no | episcopal 4 (36) | not read | presbyterian | presbyterian |
| Kings or judges | 0.82; 0.73 | no | judges 10, kings 1 (29) | not read | kings, 6 to 2 | judges, 8 to 3 |

Five of the eight questions passed the reader's check. On three the reader could not be trusted
enough, mostly on passages reporting the other side, and the book's answers there are left unread,
though they lean the way a reader of the book would guess (gifts continue; judges over kings). On
the Trinity, the check is thin: the antitrinitarian works gave only 2 passages the rule caught, and
the book's 8 sided passages split evenly.[[ref:data/lab/debates/partb_v4.json]]

On the four readable questions where the book takes a clear side, it is against infant baptism,
against universal salvation, for free will, and against a paid clergy. Set beside each era's most
common side, that combination matches print of 1640-1659 on two questions (universal salvation and
paid clergy) and print of 1815-1829 on one (paid clergy). On universal salvation the 1815-1829
sample leaned the other way, 10 passages to 8, because so much of the American religious print the
library holds from those years is Universalist. The book's sides are each a minority view in most
eras' print, and together they are the sides of a believer-baptist, free-will, anti-Universalist
dissenter. Parts of that combination are old: Grantham, one of the reference writers, argued believer
baptism and free will in 1670s England. In the book's own decade it was close to the position of
the Free Will Baptists. A count of sides cannot tell which of those neighbours the book is nearest.[[ref:data/lab/debates/partb_v4.json]]

What each reading expects. On the 1820s reading, a writer in western New York takes the dissenting
side his neighbours took, and those sides were argued around him. On the believing reading, the
book's prophets teach believer baptism (Moroni 8), free agency (2 Nephi 2) and the punishment of the
unrepentant, and those are doctrines that any later reader would sort into one camp of his own day.
A tight translation would give that camp's vocabulary only by coincidence; a loose one would give
it naturally. The sides do not separate the readings. They show only that the book's agenda, read
for sides, does not single out the 1820s either: it matches the most common side of the 1640s and
1650s at least as often as that of the 1820s.

**Five phrases, counted.** One small piece is plain counting and needs no rule: five of the book's
doctrinal phrases, by decade, in 31,901 religious works.

| Phrase (times in the Book of Mormon) | In print from | In the 1820s |
| --- | --- | --- |
| infinite atonement (3) | one book in the 1670s, then the 1730s on | a little above earlier decades |
| plan of salvation (3) | 1740s | steady since the 1750s |
| probationary state (3) | a few uses from the 1670s; regular from the 1740s | steady since 1800 |
| demands of justice (4) | 1640s | commonest in the 1720s and 1740s |
| fall of man (5) | throughout | |

None of the five is new in the 1820s. That neither supports nor undoes Campbell. He said the book
took sides in the arguments of his day, not that it coined their words.

**Vogel's narrower form, his way.** In 1993 Dan Vogel argued one topic in depth: universal
salvation ("Anti-Universalist Rhetoric in the Book of Mormon", in *New Approaches to the Book of
Mormon*, pages 21 to 52). He set the book's arguments beside American preachers against
Universalism from 1775 to 1825 and found the same ones. Nephi's latter-day voices who say "eat,
drink, and be merry" and that God "will beat us with a few stripes, and at last we shall be saved"
(2 Nephi 28:7-8). Amulek's answer that the Lord will not "redeem them in their sins, but to redeem
them from their sins" (Alma 11:37). Dying in one's sins, the lake of fire and brimstone, the
unpardonable sin, the state of the soul between death and the resurrection, weeping and gnashing of
teeth, the second death, "restoration" turned against the sinner (Alma 41), mercy that cannot "rob
justice" (Alma 42:25), an infinite atonement, this life as "a probationary state", endless
punishment, unquenchable fire, "no hell" and "no devil", free agency, and the natural man as an
enemy to God. I wrote each of his arguments as a phrase rule, nineteen in all, each tied to his
page. All nineteen are in the 1830 text.[[ref:data/lab/debates/vogel_v4.json]]

**What I added.** Vogel compared the book with one side of the argument, in one period. Are these
phrases a mark of anti-Universalist writing, and of his period in particular? I counted the same
nineteen in five bodies of print, chosen by title before anything was counted: twelve American
books against Universalism, 1775 to 1829, including the three he quotes (Croswell, Cleaveland,
Hopkins); eight Universalist books, 1783 to 1824 (Chauncy, Winchester, Ballou and others); seven
books defending eternal punishment from 1665 to 1740, before there was an American Universalist
movement (Hammond, Strong, Whitefield and others); and 100 ordinary religious works from each of
1700-1769 and 1815-1829. First a check: the phrases must pick out the debate at all. They do. The
anti-Universalist books use them about 13 times as often as ordinary religious print of the same
years, against a bar of 3.[[ref:data/lab/debates/vogel_v4.json]]

| Per 100,000 words | Book of Mormon | Against Universalism, 1775-1829 | Universalist, 1783-1824 | Defending hell, 1665-1740 | Religious print, 1815-1829 |
| --- | --- | --- | --- | --- | --- |
| All nineteen phrases | 40.2 | 196.1 | 99.4 | 157.1 | 15.3 |
| Endless, everlasting or eternal punishment | 10.1 | 94.0 | 45.1 | 91.3 | 10.5 |
| Lake of fire, fire and brimstone | 3.6 | 17.5 | 12.0 | 17.7 | 0.5 |
| Unquenchable fire | 1.1 | 18.6 | 6.2 | 9.8 | 0.3 |
| Infinite atonement, sacrifice or guilt | 1.1 | 17.8 | 7.0 | 2.5 | 0.2 |
| Saved or redeemed *in* their sins | 1.8 | 0.4 | 0 | 0 | 0.03 |
| A probationary state | 3.3 | 3.1 | 0.9 | 0 | 0.3 |
| Mercy and the demands of justice | 3.3 | 1.2 | 0.3 | 0.5 | 0.1 |
| Phrases present, of 19 | 19 | 19 | 17 | 13 | 17 |

Three things come out of it.

The book is about the subject, but much less than the debate's own books are. Its rate is 2.6 times
ordinary religious print of its own years, and a fifth of the anti-Universalist books'. Most of the
gap is the imagery of hell: endless punishment, the lake of fire, the fire that is not quenched. The
book uses them between a fifth and a seventeenth as often as either the American preachers or the
older defenders of hell.

The American debate does have a vocabulary of its own. Measured by the mix of the nineteen phrases,
the books against Universalism sit closer to the Universalist books they answered (a distance of
0.18) than to the defenders of hell of 1665 to 1740 (0.25). The two sides of the 1780s to 1820s
shared terms the older writers did not use: an infinite atonement, restoration to happiness, a
probationary state.[[ref:data/lab/debates/vogel_v4.json]]

The book's mix is near none of the five. Its distance to every body is 0.39 to 0.46, nearest the
ordinary print of 1700-1769 (0.39) and then the anti-Universalist books (0.40). What it has is a
handful of the arguments about moral logic rather than about torment. Six of its phrases never occur
in the seven older defenders of hell: "a few stripes", saved "in their sins", restoration to
happiness, a probationary state, "no law ... no sin", and the natural man as God's enemy. All six do
occur in the American anti-Universalist books, though rarely. "Saved in their sins" is in the book
five times and in those twelve books three times, so these are small numbers.

What each reading expects. On the 1820s reading, the book borrows the arguments a western New York
writer heard against the Universalists around him, and the few arguments that are new after 1770 are
where that would show. On the believing reading, Alma and Amulek answer an ancient sect that taught
that all would be saved (Alma 1:4 has Nehor teach it outright). With a tight translation the
wording is given; with a loose one, Joseph Smith would put an ancient argument in the terms of his
own day's debate, which would also put these phrases there. The count separates something narrower
than either reading: the book's agenda on this question is not the old case for hell, and its few
distinctive phrases are ones the period's debate also used. It does not show the book repeating
that debate's preaching as a whole. On the measure of the whole mix, the book is not close to the
American preachers Vogel quotes. Seven older books of 200,000 words are a small body, and a larger
set of pre-1770 writing on hell would be the next check.

**What it means, and what it doesn't.** Campbell's list, as a list, is not a mark of the 1820s:
English print of the 1640s covers it as fully. Most of it is what Protestants argued about for two
hundred years, so finding these questions in the book fits an 1820s writer and an ancient record
written for a later day equally well. The one topic on his list that is new in the book's era is the
secret society, and that is where a test can say more (BOM-123).[[ref:data/lab/debates/check.json]][[ref:data/lab/debates/check_v2.json]][[ref:data/lab/debates/replication_v3.json]][[ref:data/lab/debates/precision_v3.json]]

The stronger claim, that the book's mix of topics dates it, could not be tested, because no
measuring stick built here could date texts whose dates are known, even with rules that read
correctly more than 80 percent of the time.[[ref:data/lab/debates/check_v4.json]] The failure is informative in
one direction: if dated texts can't be placed by the doctrines they discuss, then "it discusses the
questions of the 1820s" can't carry the weight Campbell put on it. But the same goes for the reply.
"These are timeless questions" can't be shown this way either. Neither reading gains or loses here.

The two narrower measures say a little more. The sides the book takes where a model could read the question and
the book takes a clear side (against infant baptism, against universal salvation, for free will,
against a paid clergy) are a dissenter's sides, and they match the commonest side of the 1640s and 1650s at least
as often as that of the 1820s.[[ref:data/lab/debates/partb_v4.json]] Vogel's narrower form holds in
part: the book's few distinctive anti-Universalist phrases belong to the American debate after 1770
and not to the older defence of hell, but the book's overall mix of those arguments is not close to
the American preachers he quotes.[[ref:data/lab/debates/vogel_v4.json]]

**What's left.** Nothing. The rules were rewritten and read again, design three was rerun, Part B
was read, and Vogel's narrower form was tested against Universalist and anti-Universalist writing.

### Chiasmus, with something to compare it to (BOM-107)

**The claim.** A chiasm says things and then says them again in reverse order: A, B, C, then C,
B, A. Matthew 10:39 is a short one: "He that findeth his life shall lose it: and he that loseth
his life for my sake shall find it." Bible scholars have long described the form as a feature of
Hebrew writing. In 1967 John Welch, then a young missionary, noticed chiasms in the Book of
Mormon, and published them in 1969 ("Chiasmus in the Book of Mormon", *BYU Studies* 10/1). The
best known is Alma 36, a whole chapter he reads as one large chiasm.

**The logic.** Chiasmus is a Hebrew way of building a passage. The Book of Mormon says its first
writers came from Jerusalem. Joseph Smith, Welch argued, was unlikely to have known of the form:
in 1829 it had been described in English only in a few specialist books, such as John Jebb's of
1820 and Thomas Boys's of 1824. So elaborate chiasms in the book would point to writers trained in
the Hebrew tradition.

The reply has always been that chiasms turn up anywhere if you look, especially in repetitive
writing, and that someone steeped in the King James Bible could pick up its patterns without
knowing their name. Boyd and Farrell Edwards, two physicists, put a number on the first point in
2004 ("Does Chiasmus Appear in the Book of Mormon by Chance?", *BYU Studies* 43/2). For a chiasm
of a given number of elements, they computed the chance of that order arising by accident. For
Alma 36, with eight elements, they gave 0.00018. They argued the number shows design, not that it
shows ancient origin. What nobody had measured was how often chiasms of this kind occur in
ordinary books.

**What each reading expects.** For Latter-day Saints, the book's writers were Hebrew in
background, so they would build passages this way, and the book should hold more chiasmus than an
ordinary English book of its time, perhaps as much as the Bible. How much survives into English
depends on the translation. A "tight" translation that keeps word order would keep the mirror
pattern in the repeated words. A "loose" one might keep the ideas in mirror order while changing
the words.

For readers who take the book as written in the 1820s, chiasms in it would come from imitating the
Bible's style, on purpose or not, or from chance in a repetitive text. The book should then hold
about as much as other books of its time, or as much as other imitations of the Bible.

**Their way first.** Welch's chiasms are found by reading, judging which ideas match. There is no
rule to rerun. The Edwards formula can be checked. Their program is no longer online, so I worked
backwards: their published chances for Alma 36 and Leviticus 24 each imply how many
"opportunities" for a chance chiasm they counted (365 and 338). One number reproduces both within
8 percent. Their arithmetic holds together, but how they counted the opportunities cannot be
reproduced from what they published.

**What I added.** One fixed rule, run on everything. Reduce the text to its content words (leaving
out small words like "the" and "and"). Around every point in the text, count how many words repeat
in mirror order going outward, each word exactly twice, once on each side, within a window of 40
content words each side. Three or more levels is a chiasm. Then run the same rule on the Book of
Mormon, the King James Bible, 360 library books of 1650 to 1830, 120 translations, 25 Bible-style
books and Joseph Smith's other texts.

A more repetitive text will throw up more chance chiasms, so each text needs its own baseline. The
plan was to compare each text with a shuffled copy of itself.

**The check.** Three parts, before the Book of Mormon was counted. Find at least 4 of 5 well-known
Bible chiasms (in Leviticus, Genesis, Matthew, Isaiah and Mark). Find at least 90 percent of
chiasms planted in ordinary prose. And on ordinary library prose, don't fire much above the
baseline (at most 1.25 times).

**What failed, and what changed.** It failed twice, and both fixes came before the book was
counted.

First it found only 2 of the 5 Bible chiasms. Two faults explained the misses. Short words kept
their endings, so "lose" did not match "loseth". And a chiasm's span was measured to the wrong
word, so every famous case seemed to spill outside its own passage. Both were fixed. The
one-word-twice rule was kept, because with those fixes it found 4 of 5. The miss is Mark 2:27
("The sabbath was made for man, and not man for the sabbath"), where the next verse says
"sabbath" and "man" a third time.

Then the plain-prose part failed: ordinary books came out at 1.30 times their shuffled copies,
over the bar. The reason is that shuffling sentences also breaks the way ordinary prose echoes a
word in the next sentence or two, so any real text beats its own shuffle. The shuffle was not a
fair baseline. It was replaced with a better one: count the same repeated words at the same
distances, but in plain repeated order (A, B, C, A, B, C). For any set of repeated words, mirror
order and plain order are equally likely unless the writer prefers one. That control keeps a
text's repetitiveness exactly and changes only the order. Its bar was set before its number was
seen. Ordinary prose came out at 0.95, and the check passed: 4 of 5 Bible chiasms, 300 of 300
planted ones.

**The result.**

| Text | Chiasms per 10,000 words |
| --- | --- |
| Book of Mormon | 34.8 |
| King James Bible | 36.5 |
| Library books (360) | 34.7 |
| Translations (120) | 36.6 |
| Bible-style books (25) | 37.3 |
| Joseph Smith's other texts (revelations, Bible revision, letters; 12) | 37.1 |

The Book of Mormon sits in the middle of the library, at the 48th percentile.[[ref:data/lab/reruns/chiasmus/result.json]]

The plain-order comparison is the sharper test. If a writer used mirror order on purpose, mirror
order should beat plain order. In the Book of Mormon, mirror order comes out at 0.89 of plain
order. In the King James Bible it is 0.94, and in the library 0.95. Nothing is above 1. The book's
figure is lower than 80 percent of library books. It is about the same with the quoted Bible
chapters taken out (0.88).[[ref:data/lab/reruns/chiasmus/result.json]]

<!-- fig:bom107_rates -->

**Alma 36.** By this rule, in a tight window of 15 content words each side, its deepest mirror run
is 5 levels, and none of 300 library passages of the same length goes as deep. But the same
chapter read in plain order reaches 6. It is a very repetitive chapter, in both directions. At the
widest window, 400 content words each side, the rule finds Edwards's eight levels, and 24 percent
of library passages of the same length go as deep.[[ref:data/lab/reruns/chiasmus/result.json]] Odds computed for one passage, with no rate
from other books beside them, are not a guide to how rare it is.

<!-- fig:bom107_alma36 -->

**The published chiasms, each with a base rate.** The count above is for the whole book. The
chiasms people actually point to are particular passages, found by reading. So I typed up every
passage-level chiasm in four published sources: Welch's 1969 article, his 1995 criteria paper,
his chapter in *Echoes and Evidences* (2002), and Parry's chapter in *Preserved in Translation*
(2020). That gave 13 Book of Mormon passages and 23 from the Bible. Then I added Parry's whole
index: his *Poetic Parallelisms in the Book of Mormon* (2007) lists 360 chiasms. Each passage
was found in the 1830 text by its opening and closing words (106 of Parry's, too short or too
changed to find that way, were read from the 1920 edition instead). Each was scored by the same
rule, and set beside 300 library passages of exactly its length: how many of them go as deep?
Welch's whole-book outline of Mosiah was left out; no window of the rule can hold a book.[[ref:data/lab/reruns/chiasmus/published.json]]

If a published chiasm were no more patterned in its words than any passage of its length, about
1 in 20 would come out rarer than 95 percent of the library passages. Far more do:

| Group | Passages | Rarer than 95% of library passages | Mirror deeper than plain order | Plain order deeper than mirror |
| --- | --- | --- | --- | --- |
| Book of Mormon: Welch's and Parry's chosen examples | 13 | 6 | 5 | 2 |
| Book of Mormon: Parry's whole index | 360 | 109 | 97 | 109 |
| Bible: the same authors' examples | 23 | 11 | 10 | 0 |

<!-- fig:bom107_published -->

So the hand-found chiasms are not chance passages: by repeated words alone, about a third of
Parry's and half of the chosen ones are rarer than 95 percent of ordinary passages of their
length.[[ref:data/lab/reruns/chiasmus/published.json]] But part of that is repetition rather than
mirror order. Of the 109 of Parry's passages that are rare, 64 are just as rare when the same words
are read in plain order. And across his whole index, as many passages repeat more deeply in plain
order as in mirror order (109 against 97). The Bible examples differ: in 10 their mirror run goes
deeper than plain order, and in none the other way. They are mostly short sayings, though (a
median of 10 content words, against Parry's 25), where a plain-order run has little room.[[ref:data/lab/reruns/chiasmus/published.json]]

Side by side, a few of the passages, with the share of library passages of the same length that
go as deep:

| Passage | Levels as published | Deepest mirror run by the rule | Library passages as deep |
| --- | --- | --- | --- |
| Mosiah 2:5-6 (Parry) | 4 | 4 | 0% |
| Helaman 6:10 (Welch) | 5 | 4 | 0.3% |
| 1 Nephi 15:9-11 (Welch) | 4 | 3 | 1.3% |
| Mosiah 3:18-19 (Welch; Parry) | 7; 6 | 3 | 4.3% |
| Alma 36 (Welch) | 10 | 8 | 28% |
| Alma 41:13-15 (Welch) | 5 | 2 | 44% |
| Isaiah 60:1-3 (Welch; Parry) | 7 | 4 | 0% |
| Genesis 7:21-23 (Welch) | 9 | 3 | 3.7% |
| Psalm 58 (Welch) | 9 | 3 | 52% |

Some of the most cited chiasms are not rare by this measure: Alma 36, as a whole chapter, and
Alma 41's list of pairs, where the reversal is of ideas, not repeated words. Some of the plainest
are very rare: Mosiah 2:5-6 ("they pitched their tents round about ... round about the
temple") and the centre of Helaman 6.[[ref:data/lab/reruns/chiasmus/published.json]] The rule
cannot see a chiasm built from matched ideas. In "whosoever shall exalt himself shall be abased;
and he that shall humble himself shall be exalted" (Matthew 23:12), only one word comes back, so
the rule finds nothing; ten of the 23 Bible examples score zero for that reason.

**Two published detectors, as a second rule.** My rule counts repeated words in mirror order.
Two published programs look at more than that, so I ran them as well, on the same texts.
Dubremetz and Nivre (2015) look for the short, tight kind ("all for one, and one for all"):
two words, then the same two in reverse order, within 30 words. They rank each candidate by
punctuation, stop words, the words in between and similar cues, with weights they trained on
hand-marked English. Schneider and others (2021) add a model trained on word meanings, so it can
match words that are not identical. Their code is public. I ported both, using a standard English
tagger in place of their parser. Schneider's program comes trained on German, and the only
English examples marked by hand are Dubremetz and Nivre's, so I trained it on those.

Both ports had to pass a check first: on Dubremetz and Nivre's own held-out examples, rank the
true chiasms above the rest. Dubremetz and Nivre's ranked them with an AUC of 0.91 (average
precision 0.56, against the 0.61 they published); Schneider's 0.98.[[ref:data/lab/reruns/chiasmus/detectors.json]]
A cut-off set on their training examples then counted the candidates in every text.

| Text | Dubremetz-Nivre, per 10,000 words | Schneider's model on the same candidates, per 10,000 words |
| --- | --- | --- |
| Book of Mormon | 0.71 | 3.17 |
| King James Bible | 1.52 | 3.42 |
| Library (360 books, 10,000 words each, pooled) | 0.29 | 1.25 |
| Bible-style books (25) | 0.34 | 1.19 |
| Joseph Smith's other texts (12) | 5.36 | 4.78 |

The book comes out above the library on both, and below the Bible on both. Among the 360 library
books it sits at the 81st percentile by Dubremetz and Nivre's count and the 92nd by Schneider's;
the Bible at the 96th and 94th. The bar set in advance for "sets the book apart" was the 97.5th;
neither the book nor the Bible reaches it.[[ref:data/lab/reruns/chiasmus/detectors.json]] Cut
into pieces as long as the library samples, 35 percent of the book's pieces have at least one
such chiasm, against 19 percent of library samples and 42 percent of the Bible's pieces. Joseph
Smith's figure comes from two texts: his first Bible revision (Genesis) and his revelations of
1832, at 22 per 10,000 words each; the rest are near the library.[[ref:data/lab/reruns/chiasmus/detectors.json]]

The book's highest-ranked candidates show what the detectors see, side by side with the
Bible's:

| Book of Mormon | King James Bible |
| --- | --- |
| "husbands love their wives, and their wives love their husbands" (Jacob) | "The fathers shall not be put to death for the children, nor the children ... for the fathers" (2 Kings 14:6) |
| "bitter for sweet, and sweet for bitter" (quoting Isaiah 5:20) | "a good for a bad, or a bad for a good" (Leviticus 27:10) |
| "the last shall be first, and the first shall be last" (1 Nephi) | "the mother against the daughter, and the daughter against the mother" (Luke 12:53) |
| the people of Coriantumr and the people of Shiz, and again (Ether) | "all mine are thine, and thine are mine" (John 17:10) |

Several of the book's best are its Isaiah quotations; the rest are the same short reversals the
Bible has.[[ref:data/lab/reruns/chiasmus/detectors.json]]

One result had to be set aside. Run on its own candidates (any two pairs of words of the same
part of speech), Schneider's model marked about one candidate in ten as a chiasm in every text,
the book and the library alike. Trained only on the tight, word-repeating kind, it cannot tell a
general chiasm from a common sentence pattern. That count measures sentence patterns, not
chiasmus, so the table uses its scores on Dubremetz and Nivre's candidates, the kind it was
trained on (a choice made after seeing the first count, and labelled so).[[ref:data/lab/reruns/chiasmus/detectors.json]]

So the second rule agrees with the first on the main point and adds one thing. The book is not
set apart from ordinary books. But counted the tight way, two words and their reversal, it has
about two and a half times the library's rate, and less than the Bible's (half of it by one
count, nearly level by the other). That middle place fits a translation that kept some Hebrew
reversals, and it fits a writer steeped in the King James Bible. The Bible-style imitations,
which also copy the Bible's manner, show none of that lift (0.34 and 1.19, at the library's
level).

**What it means, and what it doesn't.** Counted by repeated words over the whole text, the Book
of Mormon has no more chiasmus than an ordinary book of its time, and leans slightly away from
mirror order. But the King James Bible does not stand out either, though its chiasms are the
reason the question is asked. A whole-text count of word repetition cannot tell the Bible from
ordinary prose.

Passage by passage it is different. The chiasms people have found by hand, in the book and in
the Bible alike, are much more patterned in their words than ordinary passages of their length;
but in the book a good share of that is repetition in any order, not mirror order. And counted the
tight way, a pair of words and its reversal, the book sits between the library and the Bible.

So the result separates less than it might seem. For the believing reading, it does not show that
the chiasms found by hand are absent: many are rare by any standard here, and a "loose"
translation that kept ideas in mirror order but not words would be invisible to the rule by
design. For the 1820s-composition reading, the book is not unusual as a whole, and many of its
hand-found chiasms repeat as deeply in plain order as in mirror order; the Bible-style
imitations, though, do not show the book's lift in tight reversals. What the test does settle is
narrower: the whole-text counts do not set the book apart, odds for one passage mean little
without the rate in other books, and with that rate supplied, about a third of Parry's chiasms are
rare, many of them for repetition rather than order.

### Other books that were dictated or "received" (BOM-125)

**The claim.** Brian Hales made the case most fully in 2019, in *Dialogue* and again in
*Interpreter*: the Book of Mormon is unlike other books that were dictated, channelled, or said to
be given by a spirit. It is longer, more complex, and was produced faster, by a man with less
schooling. His figures for the book: 269,528 words, a reading level of about grade 11, 5,600 to
5,900 different words, 337 names. Scott Dunn had argued the other side in 2002 ("Automaticity and
the Dictation of the Book of Mormon", in *American Apocrypha*): automatic writing and trance
dictation do produce long, complex books from people with little schooling, so the Book of Mormon
is not unique in that way.

**The logic.** Many people have produced books they said came from outside themselves: Emanuel
Swedenborg's visions, the spirit "Patience Worth" dictating novels through Pearl Curran, Andrew
Jackson Davis's trance lectures. If the Book of Mormon is one more of these, an ordinary human
process can explain how it was made. Hales's argument is that it stands apart from all of them, so
that explanation falls short. Dunn's is that it falls within their range.

**What each reading expects.** For Latter-day Saints, the book is a translation of an ancient
record, made by the gift and power of God. Hales's argument expects it to stand above the other
received books in length, complexity and richness. A believing reader need not expect rich
English, though: the book speaks of its own "plainness" (2 Nephi 25 and 31), and a translation
can be plain.

For readers who take the book as written in the 1820s, it was dictated at speed by a young man
with little schooling, leaning on the King James Bible. That expects a narrow vocabulary, much
repetition and borrowed phrasing, within the range of the other received books or at its plain
end.

Hales's case rests on several legs: length, complexity of language, the plot holding together,
speed, and the dictator's schooling. This test can measure the language. It cannot measure the
others.

**Their way first.** Hales compared sixteen channelled texts by length, by how they were produced
and by their makers' schooling. He gives no vocabulary or reading figures for any of them, so his
own comparison is a table of lengths, not a measurement. What can be checked is his count for the
Book of Mormon, on the 1830 text, with the rules written down:

| | Hales | Counted here |
| --- | --- | --- |
| Words | 269,528 | 265,197 |
| Different words | 5,600 to 5,900 | 5,818 |
| Names | 337 | 381 (a different rule) |
| Reading grade | about 11 | 15.6 |

The first three come out close. The reading grade does not, and the reason is printing, not
writing. The 1830 printer ran clauses together into very long sentences, and reading-grade
formulas count sentence length. Hales used a modern edition, with shorter sentences.

**What I added.** Hales's comparison is length and schooling. Dunn's is a list of cases. Neither
puts the books on one scale. So I collected 23 long books that were dictated or said to be
received, and measured every one the same way, 20,000 words at a time: Milton's *Paradise Lost*
(dictated after he went blind), five works of Swedenborg, Davis's *Principles of Nature*, the first
volume of *Oahspe*, the Koran in Sale's English, Mary Baker Eddy's *Science and Health*, two
Patience Worth novels, three late novels Henry James dictated to a typist, Scott's *Bride of
Lammermoor* (dictated during an illness), and the English prophets Joanna Southcott, Richard
Brothers and John Wroe, among others. The measures: how many different words, sentence length,
reading grade, names, how often the text repeats its own six-word phrases, and how much of it is
in King James phrasing.

**The check.** Before the Book of Mormon was measured, each measure had to get known cases right.
The six McGuffey readers, graded first to sixth by their compiler, plus Gibbon above them, had to
come out in order. They did, on every vocabulary and sentence measure (rank correlation 0.93 to
1.00; the bar was 0.85). The name count had to track the number of people and places a Bible
reference database gives for each book of the King James Bible; it did (0.99). And when repeated
phrases and King James verses were planted into Gibbon and the sixth reader, the measures had to
find them; they recovered them in full (median 100 percent; every run between 95 and 101).

**What failed, and what changed.** One measure missed. A second way of counting names, counting
only names that turn up at least twice, tracked the Bible database in order but came out at about
half its totals, short of the bar set in advance. It was dropped, not adjusted until it passed.
Ten measures were left.

**The result.**[[ref:data/lab/reruns/dictated_texts/result.json]][[ref:data/lab/reruns/dictated_texts/check.json]]

| Measure, per 20,000 words | Book of Mormon | The 23, middle | The 23, lowest to highest |
| --- | --- | --- | --- |
| Different words | 1,679 | 2,625 | 1,672 to 4,226 |
| Words per sentence | 39.9 | 24.4 | 11.3 to 44.8 |
| School grade needed to read it | 15.8 | 10.3 | 4.1 to 18.3 |
| Names | 75 | 106 | 30 to 442 |
| Share of words in King James phrases | 24% | 2% | 0.4% to 26% |
| Share that repeats its own earlier phrases | 7.0% | 0.9% | 0 to 4.5% |

<!-- fig:bom125_measures -->

On eight of the ten measures the Book of Mormon is inside the range of the other received books.
On two it is outside, and both point the same way. Its vocabulary is the second narrowest of all
24, next to Swedenborg's *Divine Love and Wisdom* (1,672 different words in 20,000), and on the
5,000-word version of the count it falls below the lowest received book by two and a half words.
And it repeats its own six-word phrases more than any of them. A typical book in the library uses
3,753 different words in 20,000; the Book of Mormon uses 1,679. Its King James share is second only
to the English prophet Richard Brothers.

The sentence and grade measures read the 1830 punctuation, so the book's high grade belongs to
the printer as much as to the dictation.

For scale, the books closest to it in repeating themselves are not received books but
imitations of the Bible. Two Bible-style books of the 1810s and 1820s that were long enough use
2,387 to 2,555 different words in 20,000 and repeat their own phrases 5 to 8 percent of the time
(the book: 7.0). Joseph Smith's other dictated texts, pooled, use 1,918 different words, repeat
themselves 6.8 percent of the time, and are 17 percent King James phrasing.

*The Urantia Book* (1955) was added after the first result, once its copyright position was clear
(a US court held the copyright invalid, and its publisher gives the text away). It is reported
beside the first result, not merged into it. Its vocabulary, 3,042 different words in 20,000, is
in the upper third of the set. With it, the book stays inside on the same eight measures and
outside on the same two.

**Hales's own sixteen.** The 23 were my list. Hales printed his own: sixteen texts, from Jakob
Lorber's *Great Gospel of John* (1851 to 1864) to *Conversations with God* (1995). Twelve could be
had free. Four were already here (Davis, Dowling's *Aquarian Gospel*, *The Sorry Tale*, *The Urantia
Book*). Seven more are on the Internet Archive in printings before 1930: Stainton Moses's
*Spirit-Identity*, Anna Kingsford's *Clothed with the Sun*, Flournoy's *From India to the Planet
Mars* (his study of the medium Hélène Smith, with her trance messages), Oliver's *A Dweller on Two
Planets*, Benner's *The Impersonal Life*, Geraldine Cummins's *The Scripts of Cleophas* and the whole
of *Oahspe*. Lorber wrote in German; only a modern English translation of his first volume is offered
free, so that row measures a translator's English. The other four are not free to read: Edgar
Cayce's readings (held by a foundation, and not one text), *The Seth Material*, *A Course in Miracles*
and *Conversations with God*. *A Course in Miracles* has since been added, and has its own part
below.[[ref:data/lab/reruns/dictated_texts/result_more.json]]

Measured exactly as before, the Book of Mormon is outside Hales's twelve on eight of the ten measures.[[ref:data/lab/reruns/dictated_texts/result_more.json]]

| Measure, per 20,000 words | Book of Mormon | Hales's twelve, lowest to highest | Where the book sits |
| --- | --- | --- | --- |
| Different words | 1,679 | 2,021 to 3,747 | below all |
| Words per sentence | 39.6 | 14.4 to 35.1 | above all |
| School grade needed to read it | 15.6 | 4.6 to 15.3 | above all |
| Names | 74 | 64 to 253 | inside |
| Share of words in King James phrases | 24% | 0.6% to 6.3% | above all |
| Share that repeats its own earlier phrases | 7.2% | 0.07% to 2.4% | above all |

<!-- fig:bom125_hales -->

Every measure points the way the first list did, only further. The narrowest vocabulary on his list
is *The Sorry Tale*, which Pearl Curran dictated in an imitation of old English (2,021 different
words in 20,000); the book uses 1,679. The texts closest to it in repeating themselves are Lorber in
translation (2.4 percent) and Dowling (1.5); the book is at 7.2. Only one of Hales's texts reaches a
grade over 15, *The Impersonal Life*, a short book of long sentences.[[ref:data/lab/reruns/dictated_texts/result_more.json]] Hales's own word counts
match ours for most of them (Davis 340,000 and 338,049 here; Cummins 128,986 and 127,321). Three do
not: *Oahspe* (298,840 against 680,817 here), *The Urantia Book* (650,070 against 1,103,930) and *The
Impersonal Life* (79,670 against 32,936 in the 1920 printing held).[[ref:data/lab/reruns/dictated_texts/result_more.json]]

The book's numbers here differ slightly from the table above (1,679 different words either way; 7.2
percent self-repetition against 7.0). Since the first run the 1830 table was corrected: the opening of
Mormon 4, 3,152 words, had been filed as a chapter summary and is now body text.

**A Course in Miracles.** Helen Schucman took the Course down in shorthand between 1965 and
1972, from a voice she said was not her own, and read her notes to William Thetford, who typed them.
The typescript before the later editing is called the Urtext. I measured a privately held copy of it,
the seven-volume combined edition of 2009. Its copyright is contested, so nothing from it is quoted
here, and the prepared text stays private.

Which parts count as the dictated text? Volumes I to IV, the Text, the Workbook, the Manual for
Teachers and its Use of Terms. That is the Course as Hales counted it. Volumes V and VI, two later
pamphlets also said to be taken down by Schucman, were scored as a second row to see whether the
choice matters. Volume VII, *The Gifts of God*, was left out: it is mostly Schucman's own poems,
published as hers.

The edition is heavily annotated. Most pages carry the editor's footnotes on variant readings, and
the text is broken by paragraph numbers, the typescript's page markers and headings with note
references. Every one of these is set in a different type size from the dictated words. So only the
words set at the body size were kept, and paragraph numbers that share the body size were removed by
their pattern. That removed 17 percent of the words on those pages. After that, the text went through
the same cleaning and the same measures as every other book here. The rule and a check were written
down before anything was measured: the editor's stock phrases ("crossed out", "mark-up", "Urtext
manuscript") had to be gone, and they were, with none left.[[ref:data/lab/reruns/dictated_texts/acim_prep.json]]

The Urtext, Volumes I to IV, comes to 501,486 words after cleaning. Hales gives 413,230. The
difference is expected: his count is of the published Course, from which much of the typescript was
cut, including many personal asides to Schucman and Thetford.[[ref:data/lab/reruns/dictated_texts/result_acim.json]]

| Measure, per 20,000 words | Book of Mormon | *A Course in Miracles* | Hales's twelve, lowest to highest | The 23, lowest to highest |
| --- | --- | --- | --- | --- |
| Different words | 1,679 | 1,990 | 2,021 to 3,747 | 1,672 to 4,226 |
| Words per sentence | 39.6 | 15.5 | 14.4 to 35.1 | 11.3 to 44.8 |
| School grade needed to read it | 15.6 | 6.8 | 4.6 to 15.3 | 4.1 to 18.3 |
| Names | 74 | 19 | 64 to 253 | 30 to 442 |
| Share of words in King James phrases | 24% | 1.1% | 0.6% to 6.3% | 0.4% to 26% |
| Share that repeats its own earlier phrases | 7.2% | 0.5% | 0.07% to 2.4% | 0.02% to 4.5% |

The Course is a plain book, but plain in a different way from the Book of Mormon. Its vocabulary is
the narrowest on Hales's list, narrower than *The Sorry Tale*, and narrower than all but two of my
23. It has the fewest names of any received text measured: it is an argument, not a story. Its sentences are
short and its grade is low, about seventh grade. It hardly repeats its own phrases (0.5 percent) and
hardly uses King James phrasing (1.1 percent). The Book of Mormon has a still narrower vocabulary,
four times the names, sentences two and a half times as long, fourteen times the self-repetition and
more than twenty times the King James share.[[ref:data/lab/reruns/dictated_texts/result_acim.json]]
Adding Volumes V and VI changes almost nothing (1,978 different words in 20,000; grade 6.8).[[ref:data/lab/reruns/dictated_texts/result_acim.json]]

With the Course added, Hales's list has thirteen measured texts, and the Book of Mormon is still
outside them on the same eight of ten measures; at 5,000 words, on the same six of eight. The Course
moves the low end of the vocabulary range from 2,021 to 1,990 words, not far enough to reach the
book's 1,679. Added to my 23, it widens no range the book falls outside.[[ref:data/lab/reruns/dictated_texts/result_acim.json]]

**All of *Oahspe*.** The first list had only its first volume (1882). The whole book, in a 1942
printing, is 680,817 words. It uses 2,961 different words in 20,000 (the first volume 2,577), names
253, and repeats itself 0.66 percent of the time.[[ref:data/lab/reruns/dictated_texts/result_more.json]] It sits in the middle of both lists.

**The 1830 punctuation, and the 1920.** The grade formula counts sentence length, and the 1830 printer
ran clauses together. So the same measures were run on the 1920 edition's text, with its own
punctuation (Project Gutenberg's copy).[[ref:data/lab/reruns/dictated_texts/result_more.json]]

| | 1830 printing | 1920 edition | The 23 received, lowest to highest | Hales's twelve |
| --- | --- | --- | --- | --- |
| Words per sentence, per 20,000 | 39.6 | 35.3 | 11.3 to 44.8 | 14.4 to 35.1 |
| School grade, per 20,000 | 15.6 | 14.0 | 4.1 to 18.3 | 4.6 to 15.3 |
| School grade, whole book | 15.5 | 13.9 | | |

Modern punctuation shortens the sentences by about a tenth and lowers the grade by about one and a
half school years. It does not bring it to Hales's grade 11. That figure is a Lexile score (1150),
a different formula he converts to a grade; this test cannot compute Lexile, which is proprietary,
so the two are not the same scale. On the grade it can compute, the book in modern punctuation is
inside both lists, and its sentences are still a shade longer than any on Hales's list.[[ref:data/lab/reruns/dictated_texts/result_more.json]]

**The book's own parts.** One window size cannot see inside the book, so each of its fifteen books
was scored on its own, at 5,000 words (five of them are shorter than that and were left out).[[ref:data/lab/reruns/dictated_texts/result_more.json]]

| Part | Words | Different words per 5,000 | Repeats its own phrases | King James share | Grade, 1830 | Grade, 1920 | Outside the 23 on |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 Nephi | 25,211 | 715 | 8.3% | 30% | 15.0 | 13.2 | vocabulary, repetition, King James |
| 2 Nephi | 29,514 | 851 | 3.1% | 44% | 12.6 | 11.8 | King James |
| Jacob | 9,171 | 650 | 19.6% | 16% | 13.9 | 13.6 | vocabulary, repetition |
| Mosiah | 31,339 | 787 | 5.2% | 23% | 15.3 | 14.3 | repetition |
| Alma | 85,430 | 764 | 6.1% | 17% | 16.9 | 14.9 | repetition |
| Helaman | 20,490 | 761 | 5.6% | 19% | 17.6 | 15.0 | repetition |
| 3 Nephi | 28,726 | 736 | 4.3% | 35% | 16.4 | 14.1 | vocabulary, King James |
| Mormon | 9,444 | 775 | 4.3% | 19% | 14.4 | 13.6 | none |
| Ether | 16,683 | 706 | 11.2% | 24% | 14.9 | 12.5 | vocabulary, repetition |
| Moroni | 6,133 | 780 | 2.2% | 16% | 15.1 | 14.0 | none |

The parts are not alike. The King James share runs from 16 percent (Jacob, Moroni) to 44 percent
(2 Nephi, with its Isaiah chapters). Self-repetition is highest in Jacob (19.6 percent; Jacob holds
the allegory of the olive tree, which repeats its own lines) and in Ether, and lowest in Moroni. The
narrow vocabulary is spread through the book: every part uses between 650 and 851 different words in
5,000, and four parts (1 Nephi, Jacob, 3 Nephi, Ether) fall below the narrowest of the 23 received
books, Swedenborg's *Divine Love and Wisdom* at 749. Mormon and Moroni, the two last books, are inside
the received range on every measure; the rest are outside on one to three, most often on
self-repetition.[[ref:data/lab/reruns/dictated_texts/result_more.json]]

**What it means, and what it doesn't.** By these counts the Book of Mormon is not more complex
than other dictated and received books, on my list or on Hales's own. It is a long book made from few words, much repeated,
with a quarter of it in the Bible's phrasing. In how much it repeats itself, it sits with Joseph
Smith's other dictations and with imitations of the Bible rather than with the received books. That cuts
against the part of Hales's case that rests on the complexity of the vocabulary and sentences.

It does not answer the rest of his case. His strongest points are things this test does not
count: the plot holding together across 265,000 words, its flashbacks, and the speed
of dictation, roughly April to June 1829. Speed is not measured here: it would need a dated
record of how each of the 23 books was produced, set beside the book's. A believing reader can also note that a plain,
repetitive English is what the book says of itself, and that a translation's vocabulary tells
little about its source. A reader who takes it as an 1820s composition can note that its language
is what a fast, Bible-steeped dictation would produce. The measures do not choose between those.

Limits of the evidence: ten measures are really about five families, so "eight of ten" is less
independent than it sounds. Thirteen of Hales's sixteen were measured. The Course is the Urtext, not the published
edition Hales counted, and its editorial matter was removed by type size, which may miss a few words
either way. Lorber's row is a modern translation. The parts are measured only at 5,000
words, where the measures are noisier.

### The geography (BOM-116)

**The claim.** The Book of Mormon describes its lands in hundreds of scattered remarks: a narrow
neck of land between an east sea and a west sea, a river Sidon running north from a southern
wilderness, cities "up" from other cities, journeys of so many days. People have fitted these to
real ground in several places. John Sorenson (*An Ancient American Setting*, 1985, and later
books) put them in southern Mexico and Guatemala, with the Isthmus of Tehuantepec as the narrow
neck; that is the view of most Latter-day Saint scholars who have written on it. Others put them in
western New York, in the Mississippi and Ohio valleys (the "Heartland" model, promoted since the
2000s), or across the whole hemisphere with Panama as the neck. The Church itself takes no
position on where the events took place.

Behind all of these sits a second claim. John Clark (1989) and Sorenson (*Mormon's Map*, 2000)
built a map from the text alone before putting it on any real ground. Clark reduced it to ten
points: the neck between two seas, the Sidon flowing from the south, the land of Nephi in a
highland about three weeks' travel south of Zarahemla, and so on. Their point is that a long book
dictated in about three months, with scattered remarks about places, never contradicts that map.

**The logic.** There are two arguments here, and they work differently. The first is fit: if the
book's geography matches region X much better than it matches other regions, that is evidence for
a real setting in region X. The second is consistency: if the remarks never contradict each other,
that is evidence that the writer had a real map in mind. Critics answer the first by noting that
the Mexican fit needs the book's "north" turned by 45 to 90 degrees, and the second by noting that a
careful storyteller can keep an invented map straight.

Both arguments need a comparison that has not been made. A fit means something only if other
regions fit worse. Consistency means something only if invented geographies contradict themselves
more often than real ones.

**What each reading expects.** On the believing reading the book describes real places, so its
statements should fit one region much better than the rest of the earth, and should rarely
contradict each other. The settings believers propose disagree about which region; a working test
would separate them. On the nineteenth-century reading the map was imagined. It could still be
consistent, if it was small or planned with care, but it should not fit one real region much
better than others. Neither prediction can be checked until the method passes on texts whose
setting is known.

**Their way first.** On every side the method is to read the verses, draw a map, and compare it
with a region point by point. None of it is a count, so there is no number to rerun. Clark's ten
points were keyed by hand from his 1989 article. Sorenson's *Mormon's Map* deliberately stays with
the text and places nothing on real ground. But Sorenson also gathered every proposal he could find
into *The Geography of Book of Mormon Events: A Source Book* (1990, revised 1992): 67 models, each
with its key placements on a real map. That book is here, and every model in it is graded below on
its own placements.

**First design: a map of towns.** One fixed rule pulled out every sentence that places one named
place against another: north of, up from, by the sea, near, so many days' journey. For a region, a
program then found the best real towns for each place, and the region's score was compared with
about 400 random patches of the earth.

**The check.** Texts whose setting is known came first. Step one worked: with the Bible's places at
their true coordinates, 71 percent of its statements hold, against 29 percent when the same places
are scattered at random. So the sentences carry real geography. Step two was the real test. Each
text had to pick out its own region ahead of 95 percent of the random ones.

| Text | Its real region | Random regions that fit as well or better |
| --- | --- | --- |
| The Bible's narrative | Palestine | 149 of 398 |
| Josephus, *Antiquities* | Palestine | 119 |
| Josephus, *War* | Palestine | 296 |
| Clavigero's history of Mexico | Mexico | 50 |
| Ramsay's American Revolution | Philadelphia | 327 |

None passed. With a few hundred towns to choose from, the program could make almost any set of
directions fit almost anywhere. The bar was not loosened until the Bible passed; that would have
fitted the check to its answer. So the Book of Mormon was not scored against any region.

What the rule found in the book: 33 statements about 23 places, none contradicting another. That
is few. The rule reads only sentences that name both places, so it misses the long description in
Alma 22. Too few statements, read too crudely, against
a map of towns that gave the program too much freedom.

**Second design: real terrain, and a different question.** This time a model read every passage
with a place in it (simulated reading) and turned each into a typed statement: north of, up from,
by the sea on which side, a river running from here to there, so many days' travel. A program then
laid the places out on real coastlines, rivers and elevation (Natural Earth and NOAA's ETOPO, both
public), on circles of land the size the story covers. The question became: on how many circles
on Earth can the whole map hold at once? If almost none, a fit means something. If a quarter of the
earth, a fit is cheap. That is exactly what a "fits region X" claim needs and never reports.

Five known texts had to pass first: the Bible's narrative books, Josephus, Xenophon's march, Lewis
and Clark, and *The Late War*. Each had to fit its own region and at most 5 percent of the earth.
And Clark's own method, tried on the Bible, had to rebuild three plain features of Palestine.

None passed.

<!-- fig:bom116_fit -->

The Bible's narrative fits 58 percent of the earth's circles, Josephus 96 and *The Late War* 93.
Xenophon fits 12 percent but not his own route. Lewis and Clark, with 338 statements, fits nowhere,
its own country included. Two more parts failed. When the model read the same passages twice in
different formats, the two readings agreed barely better than chance (kappa 0.26, against a bar of
0.7). And Clark's method on the Bible rebuilt one of the three features of Palestine (the Jordan
running south into the Salt Sea), not the sea to the west or the hill country up from Jericho.

The two failures explain each other. The more a text says, the more chances one misread statement
has to rule out every place, its own included; that is what happened to Lewis and Clark. The less
it says, the more places it fits. So the count measured how much each text says and how well it
was read, not where it is set.

**Consistency.** The second half of the design asked the other question: do real geographies
contradict themselves less often than invented ones? The model read every place passage in seven
real first-hand accounts and ten invented stories. The real ones gave plenty: Park's African
travels 308 statements, Pike 158, the Bible's narrative 104. The invented ones gave almost
nothing: *Gulliver* 9, *Treasure Island* 2, the Oz books 2 and 1, Spalding's manuscript 4. Only
*The Mysterious Island*, with 16, gave enough for a single chance to contradict itself.

So invented worlds were chosen for their geography. Thirty works were screened by a plain count of
phrases like "north of", "to the west" and "days' journey", and the nine that state directions most
often were read: Burroughs's Caspak, Pellucidar and later Barsoom books, Joseph Hall's *Discovery
of a New World* (1613), *Symzonia* (1820), Verne's *Off on a Comet*, William Morris's *The
Sundering Flood* and *The Roots of the Mountains*, and *The Worm Ouroboros*. They said more: *The
Worm Ouroboros* 70 statements, Hall 37, *The Roots of the Mountains* 23. Most still gave a
handful: *Symzonia* 1, Caspak 6, *Off on a Comet* 8.

<!-- fig:bom116_statements -->

The check needed six invented worlds with a measurable rate of self-contradiction, and got three.
Real and invented maps did not separate either: an AUC of 0.71 pooled and 0.61 for the new worlds
alone, against a bar of 0.8. A second, blind reading of a sample of each text agreed with the first
only weakly, with kappa from 0.63 (Pellucidar) down to about zero (*The Roots of the Mountains*).
Morris's medieval world of dales, fords and burgs is hard to pin down even for a careful reader.
So "this map contradicts itself" is partly the reader's uncertainty, not the author's.

One more search went after the strongest case: worlds whose authors drew them on a map, and
wrote about them at length. Hardy drew Wessex for his novels, Trollope drew Barsetshire, Baum
printed a map of Oz in 1914, and Branwell Brontë drew the Glass Town that he and Charlotte wrote
about as children. Cabell's Poictesme, Dunsany's Elfland and three more of Morris's worlds were
added as long invented worlds of the same era. I screened 38 books by the same phrase count:
eleven Wessex novels and story collections, six
Barsetshire novels, twelve later Oz books, four of Cabell's, Charlotte Brontë's Glass Town stories,
Dunsany's *The King of Elfland's Daughter* and three more of Morris.[[ref:data/lab/setting/geography2/maps_screen.json]]
Only two cleared the bar: Dunsany at 3.9 phrases per 10,000 words, and *Rinkitink in Oz* at exactly
3.5. The rest stated directions rarely. The best of Hardy managed 1.3, and Trollope's Barsetshire
novels 0.1 to 0.4.

| World | Books screened | Best screen rate (bar 3.5) | Read | Consistency statements (12 needed) |
| --- | --- | --- | --- | --- |
| Hardy's Wessex | 11 | 1.3 | no | not read |
| Trollope's Barsetshire | 6 | 0.4 | no | not read |
| Baum's Oz, later books | 12 | 3.5 | *Rinkitink in Oz* only | 9 |
| Cabell's Poictesme | 4 | 0.8 | no | not read |
| Brontë's Glass Town | 1 | 2.4 | no | not read |
| Dunsany's Elfland | 1 | 3.9 | yes | 3 |
| Morris, three more books | 3 | 2.0 | no | not read |

The two that were read said almost nothing a contradiction could be counted on: *Rinkitink* gave 9
consistency statements and Dunsany 3, with no chance to contradict in either. Two readers barely
agreed on what they said (kappa 0.14 and 0.00; the second reading here was by opus).[[ref:data/lab/setting/geography2/result_maps_panel.json]]
Across all three panels, still only three invented worlds have a measurable rate: Hall's southern
continent, the later Barsoom books and *The Mysterious Island*. Six are needed. Real and invented
maps still do not separate (AUC 0.71). This is the finding. Even worlds their authors drew on
maps, told over hundreds of pages, do not put their geography into words densely enough to be
caught contradicting themselves this way. The map stays on the endpaper; the story only travels
across it.[[ref:data/lab/setting/geography2/result_maps_panel.json]]

The Book of Mormon gave 29 statements, 2 chances to contradict, and no contradictions. With no
working comparison, that cannot be called either usual or unusual.

**Two scholars' readings beside the model's.** Everything above rests on one model's reading of
the book. Two careful human readings of the same map exist and are free to read: John Sorenson's
*Mormon's Map* (2000) and John Clark's 1989 key. Both build the map from the text alone, before
putting it anywhere on Earth. So I turned each into a table of the same kind as the model's: every
relation between two of the book's places that the author says the text states, such as "Manti is
south of Zarahemla" or "the land of Nephi is up from Zarahemla". Then I asked how much of each
scholar's table the model's own reading of the book also states, and how much it contradicts.

The keying itself was done by models, not by hand: sonnet read each passage of the two scholars,
and opus read every passage again without seeing the first answer. That is simulated judging by an
AI model, and two checks were set on it first. The two readings had to agree (kappa of at least
0.7), and the first reading of Clark's article had to recover at least 70 percent of his ten
points as I had keyed them by hand earlier. Both missed. The two models agreed with a kappa of 0.51
on Clark and 0.27 on Sorenson, whose long book argues, hedges and revises as it goes. The keying
recovered 17 of the 29 features of Clark's ten points (59 percent) and rebuilt 7 of the 10
points. So what follows is a reading, not a result, and it uses only the relations both models
keyed.[[ref:data/lab/setting/geography2/result_scholars.json]]

| | Sorenson, *Mormon's Map* | Clark, 1989 key |
| --- | --- | --- |
| Relations keyed by both models | 75 | 120 |
| On places the model's reading also names | 52 | 84 |
| Of those, also stated by the model | 28 (54%) | 39 (46%) |
| Of those, contradicted by the model | 0 | 0 |
| The model's relations on this scholar's places | 48 | 56 |
| Of those, also stated by the scholar | 24 (50%) | 33 (59%) |

The yardstick is the two scholars against each other. Of Sorenson's relations on places Clark
names, Clark states 62 percent; of Clark's on Sorenson's places, Sorenson states 46 percent. In
the first readings they contradict each other once: Sorenson's text, as keyed, puts the city of
Zeezrom west of Manti and Clark's east of it, both from Alma 56. The model's reading contradicts
neither scholar anywhere.[[ref:data/lab/setting/geography2/result_scholars.json]]

<!-- fig:bom116_scholars -->

So where the model's reading and the scholars' talk about the same places, the model reads the
map much as the scholars read each other: about half of either one's relations show up in the
other, and none is turned around. What the model misses is coverage. About a third of each
scholar's relations involve a place the model's table never names at all (23 of Sorenson's 75,
36 of Clark's 120). A believer who reads the map as Sorenson does and a reader who thinks the map was imagined should both expect
this: a careful reader of a consistent text finds the same relations, whoever wrote it. The
comparison tests the reading, not the origin.

**The published models, on their own ground.** Everything above asked whether the book's map
picks out a region. A narrower question can be put to each published model: put the book's places
where its author put them, and count how many of the book's own statements hold. Sorenson's
*Source Book* summarises 67 models, from the 1830s to 1992, each with its key placements: the narrow
neck, the river Sidon, the cities of Zarahemla and Nephi, Bountiful, Cumorah, and more.

His own model appears there as "Sorenson 1955", and the entry names *An Ancient American Setting*
(1985), chapter 1, as its source. The neck is the Isthmus of Tehuantepec, the Sidon the Grijalva,
Zarahemla the ruin of Santa Rosa in Chiapas, Nephi the ruin of Kaminaljuyu in Guatemala City,
Bountiful the east side of the Coatzacoalcos basin, and Cumorah Cerro El Vigía in the Tuxtla
mountains. This is his model as given in the Source Book. The 1985 book adds a city-by-city list,
which I did not use, and need not. Those cities hang off the same anchors. A misfit at the anchors
cannot be rescued by adding cities, and a fit at the anchors stands on its own.

A model read each entry for the modern place it names for each of 29 of the book's places, and a
second model read every entry again without seeing the first answer. That is simulated judging by
an AI model (sonnet, then opus). The two agreed well: on whether an entry places a given place at
all, kappa 0.90; where both placed it, 363 of 377 times within 100 km.[[ref:data/lab/setting/geography2/result_sourcebook.json]] Each name was then looked
up in GeoNames, the open world gazetteer, by a fixed rule and no model: the same name, in the same
country and state, of the stated kind (river, hill, town or ruin). A name not found was left out.

The scoring is the one this section already uses. The book's statements, as the model read them,
are tested at the model's points, against 1,000 random placements of the same places inside the
model's own region. The rule was rerun on the Bible first: its places at their true coordinates hold
62 percent of its statements, ahead of every random placement.[[ref:data/lab/setting/geography2/result_sourcebook.json]] A model needed at least five of the
book's statements on places it locates, and passed if it beat 99 percent of the random placements.
A second comparison moves each model's whole layout, shape intact, to 1,000 random places on land
elsewhere on Earth.

Thirty-six of the 67 models have five statements or more. Eight place nothing on a real map (internal
maps such as Clark's own and Ludlow's), and 23 locate too few of the book's places.[[ref:data/lab/setting/geography2/result_sourcebook.json]]

Sorenson's 1955 model meets six of the book's statements, and five hold. The Sidon is a river. There
is sea within reach on both sides of Bountiful. The land of Nephi stands higher than Zarahemla (the
reading has this twice, for Nephi and for Lehi-Nephi). The one that fails is Zarahemla "near" Nephi:
Santa Rosa and Kaminaljuyu are about 200 km apart. Five of six is 83 percent, above the Bible's 62.
But the same places scattered at random in the same region, a circle 1,200 km across, hold half the
statements on the median, and 4 percent of scatters do as well as his. That puts him at the 96th
percentile, under the bar. With six statements the bar can only be cleared by meeting all six. The
same holds without the chapters that quote the Bible (96th percentile), and with his north turned 45
or 90 degrees, as he later proposed (95th and 97th).[[ref:data/lab/setting/geography2/result_sourcebook.json]]

None of the six is a direction or a distance. The places his entry names happen to meet only the
book's statements about water and height. His Desolation, the Tuxtla mountains, was not found in the
gazetteer under the rule, and his land northward is an area, not a point. So at his anchors the
book's own directions and distances, as the model read them, could not be tested at all. Moved
elsewhere on Earth, his layout holds none of the six on the median, and his real ground beats 99
percent of those places: the ground under it has a river, two seas and a highland where the book
wants them.[[ref:data/lab/setting/geography2/result_sourcebook.json]] Any layout drawn on a real map with the book in hand should manage that.

Clark's ten points carry the directions and distances. At Sorenson's points, 15 of the 21 features
that can be graded pass with north as printed; with north turned 45 degrees, 18 of 21; at 90 degrees,
16. Random placements pass about half. His 18 beat every one of them.[[ref:data/lab/setting/geography2/result_sourcebook.json]] With the turn, the land of
Nephi lies south of Zarahemla and Cumorah north of Bountiful as Clark's key wants. At every turn the
isthmus fails (it is wider than Clark's key allows), and so do the waters of Mormon and Bountiful's
point. This comparison had no bar set in advance, and Clark's points are Clark's reading of the
book, not the model's.

Among the other models, one of 36 clears the bar: Holley's 1983 western New York, five of nine at
the 99th percentile. It drops under the bar (94th) when only the placements both readers agree on are
used. Pierce 1954 (Honduras), Curtis 1988 (Niagara), Driggs 1925 and Sorenson come next, at the 96th
to 98th. With 36 models tested, one at the 1-in-100 level is about what chance alone gives. On
Clark's points, 6 of the 58 models that can be graded beat 99 percent of random placements with
north as printed: three hemispheric models (Gunsolley 1922, Reynolds 1880, Ricks 1904), two
Mesoamerican (Palmer 1981, Porritt 1985) and Pierce 1954.[[ref:data/lab/setting/geography2/result_sourcebook.json]]

<!-- fig:bom116_models -->

| Model (Source Book) | Area | Places located | Book statements scored | Of them, direction or distance | Statements that hold | Random placements, median | Percentile among random placements (bar 99) | Percentile, layout moved elsewhere | Percentile, agreed placements only | Clark's features passing | Clark: percentile among random placements |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Holley 1983 | New York area | 11 | 9 | 3 | 5 | 22% | 99.0 | 99.4 | 94.3 | 10 of 14 | 95.7 |
| Pierce 1954 | Honduras | 10 | 9 | 4 | 5 | 22% | 97.6 | 99.7 | 97.3 | 12 of 14 | 99.0 |
| Curtis 1988 | Northeastern North America | 14 | 13 | 6 | 6 | 15% | 97.5 | 99.7 | 96.3 | 13 of 20 | 98.8 |
| Driggs 1925 | Northern Central America | 7 | 10 | 2 | 5 | 20% | 96.9 | 99.3 | 98.5 | 7 of 9 | 95.9 |
| Sorenson 1955 | Mesoamerica | 8 | 6 | 0 | 5 | 50% | 95.8 | 99.3 | 96.2 | 15 of 21 | 98.2 |
| Allen 1989 | Mesoamerica | 11 | 11 | 3 | 5 | 27% | 90.1 | 96.7 | 56.5 | 11 of 15 | 78.8 |
| Hauck 1988 | Mesoamerica | 11 | 10 | 3 | 4 | 20% | 89.2 | 83.2 | 89.4 | 11 of 14 | 93.0 |
| Lowe 1960a | Mesoamerica | 9 | 11 | 3 | 4 | 18% | 89.0 | 96.0 | 84.9 | 12 of 15 | 98.9 |
| Kocherhans 1986 | Andean South America | 5 | 5 | 1 | 3 | 40% | 88.2 | 75.5 | 88.0 | 7 of 11 | 75.0 |
| Peay 1992 | Southern Mesoamerica | 4 | 7 | 4 | 3 | 29% | 83.8 | 42.4 | not scored | 2 of 4 | 35.5 |
| Lowe 1970s | Mesoamerica | 7 | 5 | 3 | 2 | 20% | 82.9 | 94.7 | 81.3 | 9 of 11 | 97.3 |
| Palmer 1981 | Mesoamerica | 12 | 11 | 3 | 5 | 27% | 82.5 | 99.6 | 88.2 | 16 of 24 | 99.2 |
| Hammond 1959 | Mesoamerica | 6 | 6 | 2 | 2 | 17% | 77.4 | 39.8 | 77.8 | 9 of 12 | 93.8 |
| Priddis 1975 | Northwestern South America | 10 | 14 | 5 | 5 | 29% | 76.3 | 87.5 | 67.7 | 5 of 13 | 57.5 |
| Sahlin 1987 | Mesoamerica | 13 | 16 | 7 | 5 | 25% | 74.8 | 97.8 | 76.9 | 4 of 11 | 52.0 |
| Quilter 1988 | Mesoamerica | 8 | 9 | 5 | 3 | 22% | 66.0 | 46.9 | 65.1 | 2 of 7 | 29.2 |
| Hills 1917 | Mesoamerica | 11 | 14 | 5 | 4 | 21% | 64.7 | 77.7 | 71.5 | 9 of 18 | 22.6 |
| Porritt 1985 | Mesoamerica | 8 | 7 | 2 | 4 | 57% | 63.2 | 96.0 | 67.2 | 13 of 17 | 99.8 |
| Ricks 1904 | Hemispheric | 9 | 7 | 0 | 4 | 43% | 63.1 | 100.0 | 62.0 | 17 of 25 | 100.0 |
| Layton 1940 | Mesoamerica | 10 | 8 | 2 | 4 | 50% | 60.5 | 100.0 | 62.2 | 13 of 20 | 95.7 |
| Steede 1975 | Mesoamerica | 5 | 6 | 2 | 2 | 33% | 59.6 | 96.8 | 58.2 | 7 of 12 | 28.7 |
| Lowe 1960b | Mesoamerica | 5 | 5 | 2 | 1 | 20% | 58.7 | 44.5 | not scored | 2 of 3 | 61.6 |
| Simmons 1948 | Mesoamerica | 9 | 10 | 2 | 3 | 30% | 41.0 | 76.6 | 28.6 | 11 of 20 | 51.5 |
| Ferguson 1947 | Mesoamerica | 5 | 6 | 2 | 1 | 33% | 39.0 | 47.6 | 37.3 | 8 of 11 | 88.2 |
| Hobby and Smith 1988 | North America and northern South America | 8 | 9 | 3 | 2 | 33% | 33.1 | 91.7 | 40.9 | 9 of 15 | 75.6 |
| Vincent 1960 | Mesoamerica | 9 | 9 | 4 | 2 | 33% | 31.2 | 89.1 | 30.8 | 7 of 15 | 17.7 |
| Lesh 1980 | Mesoamerica | 11 | 10 | 2 | 2 | 30% | 30.9 | 74.6 | 30.1 | 13 of 20 | 88.5 |
| Jakeman 1940s | Mesoamerica | 7 | 7 | 2 | 2 | 43% | 30.5 | 95.7 | 53.7 | 6 of 13 | 9.2 |
| Warren 1961 | Mesoamerica | 10 | 12 | 6 | 2 | 25% | 29.3 | 97.4 | 30.9 | 11 of 16 | 94.6 |
| Robison 1977 | Mesoamerica | 11 | 14 | 7 | 3 | 29% | 28.8 | 23.3 | 18.6 | 7 of 16 | 58.2 |
| "Plain Facts" 1887 | South America | 6 | 8 | 1 | 2 | 38% | 28.1 | 60.3 | 48.3 | 11 of 17 | 88.5 |
| Norman 1966 | Mesoamerica | 8 | 8 | 2 | 1 | 25% | 27.1 | 42.4 | 25.8 | 9 of 15 | 68.0 |
| Warren 1960 | Mesoamerica | 9 | 10 | 5 | 2 | 30% | 22.2 | 92.4 | 47.2 | 9 of 18 | 51.8 |
| Davila 1961 | Mesoamerica | 6 | 7 | 1 | 1 | 29% | 16.2 | 40.8 | 16.4 | 5 of 10 | 7.0 |
| Bagley 1927 | Mesoamerica | 12 | 8 | 1 | 0 | 38% | 5.5 | 25.3 | 5.2 | 10 of 22 | 30.6 |
| Loving 1976 | Mesoamerica | 8 | 10 | 3 | 0 | 20% | 5.5 | 40.6 | 7.8 | 5 of 12 | 7.7 |

The 31 not scored, because they place nothing on a real map or locate too few of the book's places for five statements: Birrell 1948, Christensen 1969, Clark 1989, Comer and Maeser 1880, DeLong-Steede-Simmons 1977, Dixon 1958, Ellsworth 1980, Erickson 1991, Ferguson and Hunter 1950, General 1830s, Gunsolley 1922, Hanson 1951, Holmes 1903, Lauritzen n.d., Layton 1938, Le Poidevin 1977, Ludlow et al. n.d., Ludlow 1976, Nielson 1987, Pratt 1866, Proctor 1988, Reynolds 1880, RLDS/Weston 1900, Roberts 1903, Sjodahl 1927, Stout 1950, Times and Seasons 1842, Tyler n.d., Washburn and Washburn 1939, Wilde 1947, Young pre-1920.[[ref:data/lab/setting/geography2/result_sourcebook.json]]

On the believing reading, the right model should fit its own anchors clearly better than chance,
and the wrong ones should not. On the nineteenth-century reading no model should, beyond what
choosing anchors with the book in hand gives. The result does not separate them. Each model's
anchors meet at most 16 of the book's statements as the model read them, and Sorenson's meet six,
none of them about direction or distance. On Clark's fuller key his anchors, turned as he turned
them, do better than any random placement; several hemispheric models do too, as printed.

**A side fact.** It needs no reading. The open radiocarbon
database p3k14c holds 5 dates from about 1000 BC to AD 1000 within 300 km of Tehuantepec, none near
Panama, 398 near the Great Lakes and 970 in the Heartland. That reflects where dating has been
collected and shared, not where people lived; the database cannot be used to compare dated
occupation between the settings.

**What it means, and what it doesn't.** Neither argument could be tested, and the reason applies to
every side. "The geography fits region X" needs two things no one has shown for any region: a
reading of the book's statements that two readers agree on, and a scale at which even the Bible
picks out Palestine from the rest of the world. That applies equally to the claim that it fits
nowhere, and it applies to the Mesoamerican and Heartland models alike. "The geography never
contradicts itself" needs invented worlds that say enough to contradict themselves, and even
invented worlds chosen for their geography rarely do, nor do worlds their authors drew on maps.
The two scholars' readings, keyed by models, share about half their relations with the model's
reading where they talk about the same places, as they do with each other, and none is turned
around; but the check on that keying missed its bar. The book's 29 statements with no
contradiction stand as a fact about the book, with nothing yet to compare them to. Graded on its own
placements, no published model beats random placements of the same places by the bar, once chance
across 36 models is allowed for; Sorenson's anchors meet too few of the book's statements to tell,
and none of its directions or distances, though on Clark's key they beat every random placement.[[ref:data/lab/setting/geography2/result_sourcebook.json]][[ref:data/lab/setting/geography2/check.json]][[ref:data/lab/setting/geography2/result_invented_added.json]]

**What could be tested further.** One result here leans one way without settling it. On Clark's
key, Sorenson's anchors match 15 of 21 features with north as printed, and 18 of 21 with north
turned 45 degrees, better than every random placement.[[ref:data/lab/setting/geography2/result_sourcebook.json]] Sorenson's model is known for a "Nephite
north" turned from true north, so this is the comparison that could favour it. It is not a
finding yet, for two reasons. The turn was tried after the fact, at three angles. And 6 of the 58
models beat 99 percent of random placements on Clark's key with no turn at all. A fair test would
take the turn Sorenson himself states, in degrees, from *An Ancient American Setting for the Book
of Mormon* (1985), fix it and a bar before running, and score his anchors once against random
placements at that turn. If they clear the bar, that would be the first result in this test that
separates his reading from chance. If they do not, the lean was the extra tries.

### "Secret combinations" (BOM-123)

**The claim.** The Book of Mormon tells of the Gadianton robbers, a band bound by secret oaths,
signs and passwords, who murder and rob and take over governments. The book calls them, and bands
like them, a "secret combination". It warns its latter-day readers in Ether 8 to watch for such
combinations in their own time.

In September 1826 William Morgan vanished in western New York after announcing a book that would
reveal the Masons' secret rituals. Masons were accused of abducting and killing him, and a wave of
anti-Masonic feeling swept western New York, the region where the Book of Mormon was dictated in
1829. It became a political party within two years.

Dan Vogel argued in 1989 ("Mormonism's 'Anti-Masonick Bible'", *John Whitmer Historical
Association Journal*) that in the years around 1830 "secret combination" meant Freemasonry "almost
exclusively", so the Gadianton robbers echo the anti-Masonic years. Daniel Peterson (1990, 1992),
Paul Mouritsen (2003) and others replied that it was an ordinary phrase for any conspiracy.
Peterson's example: Andrew Jackson, himself a Mason, used it of Henry Clay's supporters in December
1826.

**The logic.** Vogel's argument rests on one step. If a phrase meant one thing, and almost only
that thing, at the moment a book was written, then the book's use of it points to that thing. If
in 1829 "secret combination" was the anti-Masonic name for the Masons, then a book that builds its
villains around secret combinations was speaking the language of the anti-Masonic movement. If the
phrase was ordinary, used of any plot, faction or gang, then the word choice tells us nothing by
itself.

**What each reading expects.** On the reading that the book was written in 1829 by someone in
western New York, Vogel's case expects the phrase to have become a near-synonym for Masonry by
then, and the book to be using it in that sense.

On the believing reading, the Gadianton robbers are an ancient band, and the English phrase is the
translation's word for them. If the phrase was ordinary English for a conspiracy, it is simply the
natural word, on either a tight or a loose view of translation. If the phrase was by then mainly
anti-Masonic, a loose view would say the translator chose a word of his day that his readers would
hear as topical; the tight view has no ready answer to why the given English would carry that
charge. Believing readers also point out that Ether 8 addresses its warning to readers of the last
days, so a fit with their time is something the text itself claims.

So the test turns on a plain historical question: in 1827 to 1830, what share of the uses of
"secret combination" were about Freemasonry?

**Their way first.** Both sides argue from examples. Vogel quotes anti-Masonic newspapers using the
phrase of the Masons. Peterson and Mouritsen quote uses that have nothing to do with Masons. Each
set of examples is real, and neither tells you the share. Nobody had reported a share by year,
which is the thing the dispute turns on.

Vogel's examples sit in one footnote, the one attached to his sentence that the phrase "was used
almost exclusively to refer to Freemasonry". There are six newspaper issues: the *Morgan
Investigator* of Batavia, New York, 29 March 1827, which prints Washington's supposed warning,
"BEWARE OF SECRET COMBINATIONS", and asks whether it does not point to the Freemasons; the
*Palmyra Freeman*, which called Masonry "a secret COMBINATION to destroy liberty and Religion"
(he dates it 17 November 1828 in his text and 17 November 1829 in the note), with two more issues
of 2 December 1828 and 10 November 1829; the *Wayne Sentinel* of 18 July 1828; and the *Palmyra
Reflector* of 30 September and 21 October 1829. All are anti-Masonic papers of western New York.
Examples chosen from anti-Masonic papers will show the Masonic sense; what they cannot show is
how often anyone else used the phrase.

None of those issues was in the newspapers I first searched, which hold no Palmyra or Batavia
paper. But the Washington line turns up in the books: *A Solemn Warning against Free-Masonry*
(1827) uses it, and the model labelled every use of the phrase in that book Freemasonry. So where
Vogel's kind of example is in the data, it is read the way he reads it.

**What I did.** I found every use of the phrase, and close variants, in 209,467 books printed from
1700 to 1830 and 114,633 newspaper pages from 1800 to 1830. There are 926.

| Years | Uses in books, per million words | Uses in newspapers, per million words |
| --- | --- | --- |
| 1780 to 1799 | 0.068 | none held |
| 1800 to 1819 | 0.036 | 0.050 |
| 1820 to 1825 | 0.084 | 0.039 |
| 1826 | 0.061 | (1 use) |
| 1827 | 0.069 | (2 uses) |
| 1828 | 0.105 | 0.59 |
| 1829 | 0.060 | 0.54 |
| 1830 | 0.082 | 0.15 |

**The first check.** A counter has to see a real change when there is one, and see none when there
is none. The word "anti-masonic" had to rise after Morgan: it went from 0.001 per million words
before 1826 to 3.5 in 1827 to 1830, more than three thousand times. Steady phrases had to stay
steady: "of the" and "in the course of" stayed within 1.2 times their middle rate across fifty
years. Both passed.

Two things are plain from the counts alone. The phrase was not new: it is in print through the
whole century before. And in books its rate does not move when the Morgan affair breaks. In
newspapers it does jump, about tenfold, in 1828 and 1829.

**Reading each use, and why a word rule failed.** Counts cannot say what each use is about, and
that is the whole dispute. The first design was a rule: call a use Masonic if a word like "mason"
or "lodge" stands within 30 words of it. Before it was trusted, it was tested on books whose titles
settle the subject. In books about Freemasonry it found only 16 of 37 uses, against a bar of 75
percent.

The misses show why. Anti-Masonic writers used "secret combination" as a *name* for Masonry ("a
powerful, secret combination") with no "Mason" anywhere near, because the whole book was about
Masons. So the rule undercounts exactly the uses that matter. The same test showed a second
problem: one passage reprinted in four or five books counted four or five times. The rule was
dropped before any use in the Book of Mormon was looked at.

In its place, an AI model reads 150 words on each side of each use, enough to see what an epithet
refers to, and labels the referent: Freemasonry, another society, a political faction or plot,
crime, trade, religion, or other. This is simulated judging, not a human reader. The model is not
told the title or the year, since the title is how the check sample was chosen, and every
Masonic-titled use is from 1827 on. A passage reprinted in several books counts once. Two
adjustments to the check were written down before the model was asked anything: the trade and
politics groups were pooled, since the trade group alone had only 20 uses, and the Masonic group's
minimum came down to 20, since counting reprints once shrinks it.

**The second check.** The model called 21 of 26 passages in Masonic-titled books Freemasonry (bar:
75 percent), and none of the passages in books on trade or politics. It passed. Then it read a
sample of 826 uses, up to 40 a year, along with every use in the Book of Mormon and in Joseph
Smith's other texts.

**The result.** The bar was set from Vogel's own words: at least 9 in 10 uses Masonic in 1827 to
1830 would mean "almost exclusively"; half or fewer would mean no.[[ref:data/lab/reruns/secret_combinations/result_judged.json]]

| Years | Share of uses that mean Freemasonry (books and newspapers) |
| --- | --- |
| 1780 to 1799 | under 1% (1 of 215) |
| 1800 to 1825 | 0 |
| 1826 | 14% |
| 1827 | 19% |
| 1828 | 33% |
| 1829 | 50% |
| 1830 | 45% |
| 1827 to 1830, together | 38% (157 uses read) |

<!-- fig:bom123_share -->

The answer is no. Before 1826 the phrase was almost always political: a faction, or a plot against
a government. After Morgan a Masonic meaning grows, but it never becomes most uses. In books alone
it is lower still: 24 percent of uses in 1827 to 1830.

Newspapers look different. Of 18 newspaper uses before Morgan disappeared, none are Masonic. Of 34
after, 28 are. That is Vogel's pattern. But 23 of those 28 come from one paper, the *Pawtucket
Herald and Independent Inquirer* of Rhode Island, which is held from September 1828 on and is about
anti-Masonry on 202 of its 279 pages. Without it, 5 of the remaining 11 uses are Masonic. The
newspaper sample after Morgan is seven titles, and none is from New York.

**Palmyra itself.** That gap mattered most for Palmyra, where the book was printed. Two of Vogel's
three Palmyra papers, the *Wayne Sentinel* and the *Reflector*, can be read free online, but only
by a person in a browser: the New York State newspaper site and the Old Fulton NY Post Cards site
both turn programs away. The third, the *Palmyra Freeman*, was put online as PDFs by the public
library in Batavia, New York. The library has since taken them down, but the Internet Archive's
Wayback Machine kept 19 issues from 1829, February to December, including one Vogel cites
(10 November). Their own text layer runs the columns together, so I read every page image again
with an OCR program. One issue's file has the same page scanned twice and is missing another; the
repeat is counted once.

The *Freeman* was an anti-Masonic paper through and through. In 303,104 words its 19 issues use
"mason" (Mason, Masonic, Masonry, anti-Masonic) 1,563 times. They use "secret combination" twice.
On 3 February a notice of an anti-Masonic book calls for "a war of extermination against
free-masonry and all other secret and odious combinations"; the model labelled that "other
society", which is the phrase's literal referent there, the other societies set beside Masonry.
On 29 October a piece reprinted from the *Orleans Telegraph* says the anti-Masons have no wish for
privileges won "through the influence of secret combinations of demagogues and office seekers";
the model labelled that Freemasonry. Two uses in 303,104 words is about 6.6 per million, roughly
twelve times the rate in the other newspapers of 1829 (0.54), so the phrase was more at home here than
anywhere else I looked. But even in the paper Vogel leaned on most, in the year the book was
dictated, it was a rare way to name Masonry, next to the hundreds of times the paper named it
outright. The 10 November issue Vogel cites has no use in the three pages that survive in this
file; whether it is on the missing page, I cannot tell.[[ref:data/lab/reruns/secret_combinations/palmyra.json]]

The *Wayne Sentinel*, Grandin's paper, turned out to be held already. Its every issue from October
1823 to December 1830 had been read off the New York State site's own text layer for the first
study: 1,429 pages, about 8.8 million words. That text layer is poor. It misses things a reader
sees at once: the Book of Mormon's title page, printed in the Sentinel on 26 June 1829, is not in
it at all. So the count below is a floor. Before counting, the text had to show the change that
certainly happened: "anti-Masonic" and its forms appear 0 times in 1823 to 1825 and 388 times in
1827 to 1830 (73 per million words). It passed.[[ref:data/lab/reruns/secret_combinations/sentinel.json]]

In those eight years the Sentinel uses "secret combination" once. It is in the issue of 18 July
1828, the very issue Vogel cites, and both models label it Freemasonry. Beside it, the same pages
use "mason" and its forms 1,164 times in 1827 to 1830.

| Paper | Years read | Words | Uses of "secret combination" | Labelled Freemasonry (both models) | "Mason" words |
| --- | --- | --- | --- | --- | --- |
| *Palmyra Freeman* | 1829 (19 issues) | 303,104 | 2 | 1 | 1,563 |
| *Wayne Sentinel* | 1823 to 1826 | 3,510,873 | 0 | 0 | 374 |
| *Wayne Sentinel* | 1827 to 1830 | 5,282,237 | 1 | 1 | 1,164 |
| *Palmyra Reflector* | 1829 to 1830 (all pages) | 723,398 | 0 | 0 | 89 |
| *Palmyra Reflector* | 1831 (to March) | 115,403 | 0 | 0 | 0 |

The *Reflector*, Abner Cole's Palmyra paper, came last. The owner saved every page of its 65
issues, September 1829 to March 1831, 453 pages in all, from the New York State site; I read the
text layer inside each page file. It never uses the phrase. That includes the two issues Vogel
cites, 30 September and 21 October 1829: both are here, four pages each, and neither has "secret
combination" in it. The *Reflector* was not an anti-Masonic paper the way the *Freeman* was; it
names Masons 89 times in 1829 and 1830. Its text layer reads well, but a word lost to it would be
missed here too, so a zero is a count of what the text shows.[[ref:data/lab/reruns/secret_combinations/sentinel.json]]

So in Palmyra, when the phrase appears, it is about the Masons or the societies set beside them:
two of its three uses are labelled Freemasonry by both models, the third "other society". But it
was rare: three uses across three papers, against thousands of plain mentions of Masons. (The second
model read the Freeman's two uses too, blind, and gave the same labels.)[[ref:data/lab/reruns/secret_combinations/sentinel.json]] Vogel's
examples are real; they are a handful.

The Book of Mormon's own 20 uses read as robber bands (15), some other secret society (3) or
political plots (2). None reads as Freemasonry. Joseph Smith's other texts have 4, all crime or a
society. The Bible-style imitation scriptures of the period have none.

**A second reader.** Every label above is one model's reading. So a second, different model read
the same passages blind, word for word the same question, without seeing the first model's labels.
This is a model's check, not a person's. It read every sampled use from 1827 to 1830 (the 157 that
decide the answer), every Book of Mormon, Joseph Smith and control use (28), and 60 uses drawn at
random from the other years.[[ref:data/lab/reruns/secret_combinations/second_reading.json]]

First it had to pass the same check as the first model, and it did: it called 20 of the 26
passages in Masonic-titled books Freemasonry (bar: 75 percent) and none of the 75 passages in books
on trade or politics.

The two models gave the same label to 192 of the 245 uses (kappa 0.72), and agreed on Freemasonry
or not for 236 of them (96 percent, kappa 0.89). Most disagreements are between neighbouring
labels: a plot against a government called "political" by one and "other" by the other, a band of
robbers called "crime" or "another society".

| Uses of 1827 to 1830 that mean Freemasonry | First model | Second model | Both models |
| --- | --- | --- | --- |
| Uses read | 157 | 157 | 157 |
| Labelled Freemasonry | 58 | 51 | 50 |
| Share, weighted as above | 38% | 34% | 33% |

The second reader puts the Masonic share a little lower, not higher. Neither comes near 9 in 10.
For the Book of Mormon's 20 uses, the second model gives no Freemasonry either: political plots
(9), robber bands (7) and other secret societies (4).

**What it means, and what it doesn't.** Peterson's side is right that the phrase was old and
general, used for a century of factions and plots. Vogel's side is right that a Masonic meaning
rose after 1826, to about half the uses by 1829. "Almost exclusively" does not hold in the print
examined here, so the word alone is not a fingerprint of the anti-Masonic years.

That takes away one argument; it does not settle the larger question. The model labels the literal
referent. A writer who described robber bands bound by oaths, signs and secret works, and meant the
Masons by analogy, gets the label "crime". That analogy, the resemblance of the Gadianton bands to
how anti-Masons described the Masons, is the heart of the 1820s reading, and counting a phrase
cannot reach it. For the believing reading, the result removes a difficulty: the book's word was an
ordinary word for a conspiracy. The likeness of the bands to Freemasonry as its enemies saw it is a
separate question that this test does not touch.

The newspapers are the weak point. Anti-Masonry was strongest in western New York, and of its
papers of 1827 to 1830 I could read three, all from Palmyra: the *Freeman* for 1829, the
*Sentinel* through poor OCR, and the *Reflector* from September 1829. The labels are simulated judging by two models; no person has checked them.

One limit stays: the *Freeman* of 1828, which holds two of Vogel's examples, and the *Morgan
Investigator* of 1827 do not survive in any copy I could find online, so those issues are not read.

### Joseph Smith's other dictated texts, and the Lectures on Faith (BOM-104)

**The claim.** Two questions that need the same tool. The first is who wrote the seven Lectures on
Faith. They were theology lessons for church elders in Kirtland, Ohio, in the winter of 1834 to
1835, printed as the "Doctrine" half of the 1835 Doctrine and Covenants and dropped from it in
1921. Three published studies have counted their words. Alan Phipps, in a 1977 master's thesis,
gave six of the seven to Sidney Rigdon, four of those with Joseph Smith editing, and Lecture 5 to
Smith. Wayne Larsen, Alvin Rencher and Tim Layton, in 1980, gave five to Rigdon, Lecture 2 to Smith
and Lecture 5 to W. W. Phelps. Noel Reynolds, in 2005, gave all seven to Rigdon.

The second question is where Joseph Smith's other dictated scripture sits: the revelations, the
Book of Moses (his revision of the opening of Genesis, 1830 to 1831) and the Book of Abraham
(printed 1842). Near the Book of Mormon, near his ordinary writing, or near someone else?

**Why it matters.** The Lectures were printed as doctrine under Joseph Smith's name as church
president, so who drafted them bears on how Latter-day Saints read them. They also matter beyond
that. Sidney Rigdon is the man most often named as a hidden hand behind the Book of Mormon, in the
Spalding-Rigdon theory first printed in 1834. A method that can find Rigdon in the Lectures, where
most scholars give him a large part, could be asked about him elsewhere. A method that cannot find him
there has nothing to say about him anywhere.

**What each reading expects.** The Lectures do not divide believers from others: all three
published studies give most of them to Rigdon. On the dictated texts, both readings expect Joseph
Smith's scripture to resemble itself. Latter-day Saints read the revelations, Moses and Abraham as
coming through the same prophet as the Book of Mormon; readers who date the book to the 1820s read
them as the same man's later work. What a fair test can add is narrower: whether a measure that can
tell these men apart on known writing puts the dictated texts with the book, with his letters, or
with someone else.

**Their way first.** All three studies, read in the original, rest on one set of texts. Phipps
used five candidates: Smith, Rigdon, Oliver Cowdery, W. W. Phelps and Parley Pratt, proposed to him
by the historian Peter Crawley. He took about 12,000 words from each (twice that for Smith), cut
quotations out by hand, and kept 12,006 words of lectures. He counted 738 small words and phrases
and used the 50 commonest. For each word and each pair of men, he asked whether the lectures' rate
fell above or below the middle of the two men's 2,000-word blocks, and multiplied the odds
together. As one text, the lectures went to Rigdon over everyone: 291 to 1 over Smith, 1,694 to 1
over Cowdery, 174,883 to 1 over Pratt. Lecture by lecture it came apart. On Lecture 2, five of his
six tests named Smith, yet his final table gives it to Rigdon with Smith editing. He did not try
the method on writing whose author was already known.

Larsen, Rencher and Layton used Phipps's own computer files for the five men, so their texts are
his. Their method was a discriminant analysis on eight words picked by the computer from a list of
38. Their answers: Rigdon for Lectures 1, 3, 4, 6 and 7, at probabilities of .988 to 1.0; Smith
for 2 at .524, with Rigdon second at .339; Phelps for 5 at .461, with Pratt next at .367. They put
88.9 percent of the men's own blocks back with the right man, but those were the blocks the method
was built from.

Reynolds paid a reader to go through Rigdon's essays and pick out his habits of phrase. The reader
found 38, such as "the sacred writers" and "saints of former days". They come 163 times in about
77,000 words of Rigdon, 98 times in the Lectures, and never in about 79,000 words of Smith's
letters and diaries.

Two things stand out from reading them together. Pratt was a candidate in both of the first two
studies, and Larsen's second choice for Lecture 5. And the "Rigdon" in all three is the same
unsigned 1833 to 1835 newspaper series, which a modern editor of Rigdon's writings gives to him:
Phipps's whole Rigdon sample, and the core of Reynolds's. Every study, including this one, takes
that attribution on trust.

I rebuilt Phipps's five samples from his tables and wrote down, before rerunning anything, what
would count as reproduced. At first three substitutions were needed. Pratt's 1835 pamphlet on the
Kirtland outrage, a quarter of his sample, was not held, so later pages of his *Voice of Warning*
stood in. Six of Smith's letters were not held; for the longest, his December 1838 letter to the
church, his March 1839 letter to the church from the same jail stood in. And where Phipps cut
quotations by hand, the rebuild cuts only what matches the King James Bible or the other
scriptures, so quotations from elsewhere stay in.

Two of those gaps are now closed. The pamphlet, *A Short Account of a Shameful Outrage*, is free
to download from LatterDayTruth.org; I read the scan again with an OCR program and took its first
three sections, as Phipps did. The six letters are on the Joseph Smith Papers site: to Martin
Harris (February 1831), Edward Partridge (May 1833), Vienna Jaques (September 1833), the church in
Caldwell County (December 1838), Emma Smith (June 1844) and Orville Browning (June 1844). Several
are in a scribe's hand, as Phipps listed them; the Harris letter is in Rigdon's. With them in,
Smith's sample follows Phipps's Table 2 letter for letter and Pratt's follows his Table 4. Pratt's
two texts come to 93 words short of six blocks once quotations are cut, so his sixth block runs on
a page into *Voice of Warning*. Each result below is given on these filled samples, beside the
substituted ones where they differ. Only the hand-cutting of quotations is still approximate.

Larsen's result does not come back. Given his 38 words, the computer picked eight: when, upon,
unto, the, it, now, that and yea. It agreed with Larsen on three lectures of seven (Rigdon for 1,
3 and 4), gave 2, 6 and 7 to Phelps, and 5 to Smith. The bar was six of seven. It also shows why
their 88.9 percent says little. On the blocks it was built from, the rebuilt version scores 97
percent. Hold out one block at a time and pick the eight words again without it, and that falls to
67 percent. On new blocks of each man's writing it never saw, it got 10 of 19 right, where
guessing gets about 4. That kind of analysis, on samples this size, moves a long way with which
texts go in.

Closing the gaps shows how far. With the six letters and the pamphlet in, the computer picks a
different eight words (when, upon, now, that, of, yea, also, this). It still agrees with Larsen on
three lectures, the same three, but now gives 2 and 6 to Cowdery, 5 to Pratt and 7 to Phelps. On
new blocks it gets 9 of 19 right.[[ref:data/lab/reruns/lectures_theirway/result_filled.json]]
Swapping a few letters for the right ones moved four of the seven answers.

Phipps's result holds up better. A first pass used only the 24 of his 50 words that need no
sorting; he sorted the others by hand into grammatical types (they come in below). On the Lectures as one text, Rigdon beats Smith 1,582 to 1 (Phipps had 291
to 1). Rigdon beats everyone else too, but by far less: 20 to 1 over Pratt, where Phipps had 174,883
to 1. Lecture by lecture, Smith against Rigdon comes out as in his table on six of seven. Lecture 4
flips, to Rigdon at about 5 to 1 where he had Smith at 13 to 1. Then the step he skipped: the same
test on new blocks of each man's own writing. The true author won 74 percent of his match-ups, and
Smith against Rigdon, eight of eight.

On the filled samples the answer holds and comes closer to his. Rigdon beats Smith 231 to 1 on the
Lectures as one text, against Phipps's 291. Lecture by lecture, six of seven match his table again,
and Lecture 4 again goes to Rigdon. On new blocks the true author wins 72 percent of match-ups, and
Smith against Rigdon seven of eight.[[ref:data/lab/reruns/lectures_theirway/result_filled.json]]

Then the 25 words I had left out. Phipps tagged each use of words like "to" and "that" with its
part of speech by hand: "to" before a verb ("to go") counted apart from "to" before a noun ("to
the house"), "that" joining a clause apart from "that" pointing at a thing. His hand coding is
lost, so a part-of-speech tagger (the spaCy program, run on this computer) did it, by rules I
wrote down before running it. One of his fifty rows cannot be read in the scan, so the run has 49
words.

| | Phipps 1977 | 24 plain words | All 49 words |
| --- | --- | --- | --- |
| Rigdon over Smith, Lectures as one text | 291 to 1 | 231 to 1 | 32,493 to 1 |
| Rigdon over each other man | yes | yes | yes |
| True author wins, new blocks | not published | 72% | 84% |
| Smith against Rigdon, new blocks | not published | 7 of 8 | 7 of 8 |

All on the filled samples. Lecture by lecture, both word lists put six of seven with the man
Phipps's Smith-or-Rigdon table names.[[ref:data/lab/reruns/lectures_theirway/result_coded.json]] The coded
words make the test sharper on writing whose author is known, from 72 to 84 percent, and they push
the Lectures further toward Rigdon. Lecture 4 still goes to Rigdon, so the one lecture that flipped
stays flipped. Lecture 6 still goes to Smith, as in Phipps's table, but only just (1.4 to 1). The
tagger is not Phipps's hand. On the ten coded words where his printed table gives a Smith-or-Rigdon
lean for the Lectures, the rerun leans the same way on six.[[ref:data/lab/reruns/lectures_theirway/result_coded.json]]
The big odds should be read the way Phipps himself warned: multiplying 49 small odds together
makes very large numbers out of modest differences.

Reynolds's count comes back, with one catch. His reader's phrases come to 1.6 per 1,000 words in
Rigdon (Reynolds had 2.1) and 4.1 per 1,000 in the Lectures (he had 4.1). In Smith's letters and
diaries the rerun does not find his zero: 28 hits in about 97,000 words, 0.29 per 1,000, against a
bar of 0.2. Every one of those hits comes from seven plain words and pairs, such as "facts" and
"calculated", that a program can only search for bare. These seven were named before the rerun to
be reported apart. Then the control he did not run: the same phrases in Cowdery, Phelps and Pratt.
With all 38 in, Cowdery reaches 94 percent of Rigdon's rate and Phelps 52 percent, which would mark
the 1830s sermon rather than Rigdon. Without the seven plain words the picture turns over: about
1.0 per 1,000 in Rigdon, 3.0 in the Lectures, none in Smith, and about 0.1 in each of the other
three men. The specific phrases do mark Rigdon and the Lectures. One caution: they were picked from
Rigdon's own essays, so his count is partly built in. The Lectures and the other men were not used
to pick them.

Four men is a small control, and all four were Rigdon's colleagues. So the 31 specific phrases
were then counted in every preacher I hold from around those years. The library has the sermons
and devotional books of 1,098 authors from 1820 to 1830 with at least 20,000 words each. The
comparison texts of the earlier study of Smith's later writing add the 1830s: Alexander
Campbell's *Millennial Harbinger* (Rigdon's teacher until 1830), Charles Finney, Lyman Beecher,
and three religious magazines of 1831 to 1844.

| Writing | Words | Specific phrases per 1,000 words | Different phrases found |
| --- | --- | --- | --- |
| The Lectures on Faith | 23,362 | 3.04 | 22 |
| Sidney Rigdon (the essays) | 83,298 | 0.97 | 27 |
| Oliver Cowdery | 22,346 | 0.13 | 3 |
| W. W. Phelps | 26,312 | 0.11 | 2 |
| Parley Pratt | 50,696 | 0.10 | 5 |
| Methodist Magazine and Quarterly Review, 1831-44 | 3,939,208 | 0.07 | 22 |
| Alexander Campbell, Millennial Harbinger | 4,626,801 | 0.04 | 22 |
| Lyman Beecher | 134,541 | 0.04 | 3 |
| Charles Finney | 409,854 | 0.03 | 6 |
| Religious Intelligencer | 526,215 | 0.03 | 6 |
| Evangelical Magazine and Gospel Advocate | 912,923 | 0.02 | 5 |
| Joseph Smith (letters and diaries) | 96,977 | 0.00 | 0 |
| Library sermon authors, 1820-30: the middle one | not published | 0.04 | not published |
| Library sermon authors: the top 1 in 100 | not published | 0.26 | not published |
| Library sermon authors: the highest (George Paxton) | 224,637 | 0.57 | 4 |

[[ref:data/lab/reruns/lectures_theirway/result_library.json]]

The bar, set beforehand, was that no more than 5 percent of the library's authors reach half of
Rigdon's rate. One of 1,098 does, George Paxton, with four phrases used over and over across a
long book. None of the 1830s writers comes near.[[ref:data/lab/reruns/lectures_theirway/result_library.json]]
The phrases do turn up in other preachers, in ones and twos: "the sacred writers", "there can be
no doubt", "acceptable to God". What no one else has is the bundle, many of them, often. Rigdon
uses 27 of the 31; the Lectures use 22, at three times his own rate. Campbell, who trained him, is
no closer than anyone else. So the specific phrases are not the common speech of the pulpits of
the time. They mark Rigdon, and the Lectures share them with him far more than with any other
preacher held.

<!-- fig:bom104_lectures -->

So: Phipps's main answer reproduces, with his gaps filled and with his coded words, and his method
passes a check he never ran. Larsen's does not reproduce on rebuilt texts, and it moves when a few
letters change. Reynolds's phrases reproduce, and pass his missing control, against his four
colleagues and against 1,098 other preachers, once the plain words are set aside.

**What I added.** A check before any answer: could any measure tell the five men apart on writing
known to be theirs? Six measures, the tools behind the first study: common words counted two ways,
its two style encoders, and small author models at two amounts of training. King James phrases
were cut out of everything first.

**The check.** Ten held-back 1,000-word pieces from each man, and every measure had to say whose
they were. Guessing gets 2 in 10. The bar was 8 in 10 on average, and no man below 5.

| Measure | Smith | Rigdon | Cowdery | Phelps | Pratt |
| --- | --- | --- | --- | --- | --- |
| Common words | 5 | 1 | 6 | 6 | 7 |
| Common words, second way | 9 | 2 | 7 | 6 | 6 |
| Style encoder one | 6 | 3 | 8 | 0 | 8 |
| Style encoder two | 7 | 6 | 6 | 1 | 8 |
| Author models, light tuning | 6 | 1 | 7 | 1 | 2 |
| Author models, heavier tuning | 10 | 4 | 8 | 1 | 6 |

**When it failed, and what changed.** Nothing reached the bar. Rigdon, the man the published
studies name, was among the hardest to recognise, and Phelps was nearly invisible. So neither the
Lectures nor the dictated texts were scored on this design. The scoring runs in two passes, the
check first and the texts second, and the second pass is refused when the check fails.

The likely cause was too little text. Rigdon's signed writing came to about 20,000 words. Four of
the five men printed in the same two church papers, perhaps through the same editor's hands.
Smith's known writing is letters and history, not doctrine. So the second design added text: 18
more of Smith's letters and notes, and the two long unsigned series from the 1833 to 1835 church
paper that the editor of Rigdon's collected writings gives to him (the same series the published
studies used). Phelps had too little text to meet the larger size rule and was dropped. Every man
got 20 training pieces instead of 8. And because Rigdon's series quote the revelations, any
eight-word run a candidate shares with the scripture texts was cut, so nobody looks close to a
target by quoting it.

**The check, again.** One measure of six passed: common words, counted the first way, at exactly
8 in 10 (Smith 9, Rigdon 5, Cowdery 9, Pratt 9). Moving one piece would fail it. The encoders and
the author models missed again.

<!-- fig:bom104_check -->

So everything below rests on one measure that only just qualified, and is read as a lean.

**The result.** Five lectures of seven go to Rigdon, as both earlier word-count studies said.
Lecture 2 goes to Smith, as Larsen had it and as five of Phipps's six lecture-by-lecture tests did,
though not his final answer. Lecture 5, the shortest at 650 words, goes to Pratt. Every margin is
thin. In Lectures 3 and 4 the 1,000-word pieces vote for Pratt even though the whole lecture goes
to Rigdon, and the runner-up is Pratt in six lectures of seven. On five lectures this lean agrees
with the rerun of Phipps's Smith-against-Rigdon test (1, 2, 3, 4 and 7). On Lecture 6 they
disagree.[[ref:data/lab/reruns/lectures_theirway/result.json]][[ref:data/lab/dictations/result.json]][[ref:data/lab/dictations/result_v2.json]]

How thin? To put a number on it I redrew everything 1,000 times: each man's twenty training
pieces, drawn again with some repeated and some left out, and each lecture's own words, drawn
again in 50-word runs. The rule set beforehand was that a winner counts as firm only if he wins at
least 95 of every 100 redraws.

| Lecture | Winner on the real text | His share of redraws | Next most often |
| --- | --- | --- | --- |
| 1 | Rigdon | 59% | Pratt, 35% |
| 2 | Smith | 67% | Pratt, 28% |
| 3 | Rigdon | 68% | Pratt, 17% |
| 4 | Rigdon | 33% | Pratt, 44% |
| 5 | Pratt | 68% | Smith, 22% |
| 6 | Rigdon | 77% | Pratt, 17% |
| 7 | Rigdon | 83% | Pratt, 16% |

[[ref:data/lab/reruns/lectures_theirway/result_interval.json]]

<!-- fig:bom104_interval -->

No lecture reaches the bar. Lecture 7 comes closest. Lecture 4 is a coin toss that Pratt wins
more often than Rigdon. Both sources of wobble matter about equally: redrawing only the men's
texts, or only the lecture's words, each leaves most lectures short of the bar on its own.[[ref:data/lab/reruns/lectures_theirway/result_interval.json]]

For the dictated texts, the same measure puts the revelations of 1828 to 1834 with Smith's own
letters: among the four men, 47 of the 52 revelation pieces are nearest his letters. With the Book
of Mormon added as a fifth reference, 40 go to his letters and 10 to the book. The Book of Moses
goes the other way: 6 of its 7 pieces are nearest the Book of Mormon. The Book of Abraham, only 4
pieces, is nearest Pratt. None of these is firm enough to call by the rule set beforehand. There is
no clear drift toward or away from the Book of Mormon across the revelations' years, and Rigdon is
never the nearest to any of them.

**What it means, and what it doesn't.** A man none of the studies chose, coming second nearly
every time, suggests the measure is recognising a kind of writing, the doctrinal essay of the
1830s, as much as a man. The Rigdon text it learned from is that same kind, from those same years,
which favours him on genre as much as on person. So: a lean toward Rigdon for most of the Lectures,
on one measure that only just qualified, and no single lecture firm when the texts are redrawn.

The older evidence for Rigdon comes out stronger than my own measure. Phipps's test, run with his
missing texts and his coded words, sends new blocks of known writing to the right man 84 times in
100 and gives the Lectures as a whole to Rigdon. Reynolds's specific phrases, which the genre
worry applies to most, turn out not to belong to the genre: more than a thousand other preachers
of the time, Rigdon's own teacher among them, hardly use them. Neither settles single lectures,
and both measure Rigdon by the same unsigned essays that a modern editor gives him. Taken
together they point the same way the three published studies did for most of the Lectures, with
Lectures 2 and 5 still in dispute.

For the dictated texts, the result does not choose between readings. The Book of Moses sitting
nearest the Book of Mormon is what a believing reader expects of two translations by the same
prophet, and what a reader who dates both to Joseph Smith's own pen expects of the same author a
year apart. The revelations sitting with his letters is expected by both as well. And it does not contradict the
first study, which put the revelations nearest the Book of Mormon among outside candidates: that
finding came from the encoders and author models, and here those could not even tell the five men
apart.

### Does it read like a translation? (BOM-102)

**The claim.** The Book of Mormon presents itself as a translation. Its first writer, Nephi, says he
writes in "the language of the Egyptians" with "the learning of the Jews" (1 Nephi 1:2), and its
last, Moroni, says the record is in a "reformed Egyptian" and that its writers would have used
Hebrew if their plates had had room (Mormon 9:32-33). Translations often keep traces of their
source. A literal translation from Hebrew can keep Hebrew word order and Hebrew idioms that English
would not produce on its own.

Two versions of the claim follow from that. The broad one: the book reads like a translation,
whatever the source. The narrow one, made by John Tvedtnes (1970, 1991), Donald Parry (2002),
Daniel Peterson (2002) and Royal Skousen (1994): it has particular Hebrew turns of phrase. "Plates
of brass" for "brass plates". "Dreamed a dream". "And it came to pass". And the one Skousen stresses
most: sentences of the shape "if ye will ..., and ye shall ...", with "and" where English puts
"then". He found these in the earliest manuscript and showed they were edited out of later
editions.

**Why it would matter, and the difficulty.** If the English carries Hebrew constructions that an
English writer would not produce, that points to a Hebrew-like original behind it. The difficulty
is the King James Bible. It was translated from Hebrew quite literally, so it is full of these
constructions already, and every American writer of 1829 knew it. In the decades before the Book of
Mormon, several Americans wrote whole books in Bible style on purpose: *The Late War* (1816), a
history of the War of 1812; *The First Book of Napoleon* (1809); and others. None had a Hebrew
original. A test that cannot tell those books from real translations detects Bible style, not
translation.

**What each reading expects.** For readers who take the book as an ancient record translated by the
gift of God, it depends on how the English came about. On the "tight" view, which Skousen holds,
Joseph Smith read off an English text given word for word. If that text rendered a Hebrew-like
original closely, it could keep Hebrew constructions, including ones the King James translators
smoothed away. On the "loose" view, he put the ideas into his own words, and any Hebrew would come
through his Bible-shaped English. Then the book would look much like King James English.

For readers who take the book as written in the 1820s, the author was writing in Bible style. He
would have the King James constructions, perhaps more of them than the Bible, as imitators often
do, and he would not have Hebrew constructions that the King James does not have.

So the features that could tell these apart are the ones the King James Bible does *not* carry.
Features it does carry are expected on every reading.

**First design: two parts.** The broad part was a classifier. It was trained on 695 books that the
library catalogue marks as translations and 1,387 written in English, and it learned from common
words and sentence shape. To pass, it had to separate unseen translations from unseen originals; it
had to call four known translations translations (the King James Bible, Sale's Koran, Whiston's two
Josephus books); and it had to *not* call most of the Bible-style imitations translations.

The narrow part was ten rules, one for each claimed construction. A rule was kept if its
construction is at least twice as common in the King James Old Testament as in ordinary prose of the
period.

**The check, and what failed.** The classifier separated the two kinds well: given an unseen
translation and an unseen original, it ranked the translation higher 88 percent of the time, and at
its cut-off it got about 80 percent of each right. But no version did all three things at once. As
built, it called all four known translations translations, but it also let most imitations through.
It scored *The Late War* as more of a translation than the King James Bible. Trained only on books
whose catalogue record names the source language, it pushed every imitation below the line, but it
pushed both Josephus translations below the line too. The check missed both ways, so the book was
not scored on "reads like a translation". What the classifier had learned was something the
imitators share with translations: an old, formal style.

The narrow part ran. Seven of the ten rules passed. Three did not, if-and among them: the King James
Old Testament uses if-and no more often than ordinary prose, so the rule had nothing to stand on.
Per 10,000 words:

| Construction | Book of Mormon | King James Old Testament | Highest Bible-style imitation | Other translations from Hebrew | Ordinary prose |
| --- | --- | --- | --- | --- | --- |
| "it came to pass" | 59.3 | 8.7 | 38.8 | 0.6 | 0.1 |
| "of" + material ("rod of iron") | 2.8 | 5.7 | 4.7 | 1.3 | 1.0 |
| "dreamed a dream" kind | 0.36 | 0.54 | 1.36 | 0.07 | 0.05 |
| "by the hand of", "from before" | 4.5 | 3.6 | 4.2 | 0.5 | 0.1 |
| "and ... and ... and" | 13.3 | 18.2 | 47.1 | 1.6 | 2.4 |
| "his ... and his ... and his" | 11.9 | 9.1 | 19.1 | 1.7 | 1.2 |
| "because that" | 1.2 | 0.25 | 0.64 | 0.02 | 0.06 |

<!-- fig:bom102_constructions -->

On four of the seven, some imitator with no Hebrew in front of him uses the construction as much as
the Book of Mormon does, or more. On the other three ("it came to pass", the compound prepositions,
"because that") none quite does.

The fifth column matters most. Nine other translations from Hebrew, made between 1783 and 1819
(Lowth's Isaiah, Blayney's Jeremiah and others), barely use any of these. So they are not what
happens when Hebrew is put into English. They are what happens in the King James Bible's English in
particular. The Book of Mormon uses four of them more than the King James Old Testament does: "it
came to pass" seven times as often, "because that" five times. Joseph Smith's Book of Moses, his
1830 dictation of the opening of Genesis, does the same with "it came to pass" (27.8).

**What that changed.** Any feature the King James Bible carries cannot answer the question, because
an imitator takes it straight from the Bible. What can answer it are constructions the King James
translators removed, which an imitator could not have learned from them. That became the second
design. And before it, the claim's own examples had to be checked.

**Their way.** Every verse that Tvedtnes, Parry, Peterson and Skousen cite for a Hebraism was keyed,
170 items, and checked in the 1830 text.

| Source | Found as cited | Reads differently in 1830 | Not as cited |
| --- | --- | --- | --- |
| Tvedtnes 1991 | 80 | 11 | 2 |
| Tvedtnes 1970 | 6 | 0 | 0 |
| Parry 2002 | 47 | 5 | 3 |
| The if-and lists (Skousen 1994, Parry 2007) | 12 | 0 | 1 |

Their examples are there, nearly all of them. Most of the "reads differently" are spelling or a
word or two ("marvellous"). Parry's counts of "and"s in his long verses are exact, five of five, and
his counts of repeated "his" are exact in six of seven (Alma 44:5 has ten, not nine). Tvedtnes's
count of "land of promise", 22, is right; "promised land" is 20, not 10. Of the if-and cases, one
verse (Helaman 12:13) could not be located. Eleven are cases that should still read "and" in the
1830 text, and all eleven do, as they do in the printer's manuscript. One more, 1 Nephi 17:50, has
"and" in the original manuscript but not in the printer's copy, as Skousen says. Peterson's point
about Genesis holds: at the ten Hebrew if-and verses he lists, neither the King James nor Young's
literal translation of 1862 writes "and"; they write "then", or nothing. One further case Skousen
gives from his *Analysis of Textual Variants* was not checked.

**Second design: what the King James removed.** The list of removed constructions came from the
Hebrew text itself. In a random sample of 100 places each, the King James keeps the doubled verb
("dying thou shalt die") once, the "in his eating" construction (for "when he ate") never, and
if-and once. These were the candidates.

The check had four parts, and the book would be scored only if all passed.

- Very literal English translations from Hebrew had to show each construction at three times the
  King James rate or more. For the doubled verb, Henry Ainsworth's 1627 translation has it 35 times
  as often, and Young 3 times. For "in his eating", Young has it 27 times as often. If-and failed.
  Ainsworth and Young, the two most literal translations held, use if-and no more than the King
  James does.
- Books that only pretend to be translations had to score like the King James. *The Late War* did.
  *The Chronicles of Eri*, Horace Walpole's *Castle of Otranto* and Psalmanazar's invented *Formosa*
  did. Macpherson's *Ossian*, presented as a translation from Gaelic, scored 3.8 times the King James
  level, and the fake *Book of Jasher* of 1751 scored 3.0. This part failed.
- In pieces of 20,000 words, literal translations had to score above imitations and pretend
  translations. They did (0.97, on a scale where 1 is perfect separation and 0.5 is chance).
- The rules' hits had to be the real construction. That part is next.

**Checking the rules' hits.** A model read the hits, up to 150 per feature and text, and said
whether each is the real construction. This is simulated judging, a model reading, not a person.
First the model had to pass its own check on sentences with known answers: 20 of 20 on the doubled
verb, 20 of 20 on if-and, 18 of 20 on "in his eating", against a bar of 18. Then the hits:

| Feature | Where the rule found it | Real, as the model read them |
| --- | --- | --- |
| Doubled verb | Ainsworth | 98 of 104 |
| Doubled verb | Young | 24 of 35 |
| Doubled verb | King James | 3 of 11 |
| "In his eating" | Young | 145 of 150 |
| "In his eating" | King James | 12 of 21 |
| "In his eating" | *Ossian* | 2 of 43 |
| "In his eating" | *A True Relation of the Holy War* | 2 of 16 |
| If-and | Young | 3 of 18 |
| If-and | Ainsworth | 0 of 4 |
| If-and | King James | 0 of 15 |

*Ossian*'s high score was mostly the rule's error: 41 of its 43 "in his eating" hits are something
else. So the pretend-translation part failed partly on false matches. And if-and fails again, more
clearly. The literal translations barely have it, and even those few hits mostly are not real: 3 of
18 in Young, none in Ainsworth. The design needs three removed constructions that literal
translators keep, and without if-and there are two. The check fails, and the book is not scored.
The if-and rule is weak in any case: of the eleven cited cases in the 1830 text, it finds four.

**A second reading of the hits.** The design also needed the hits read by someone other than the
first model. A sample of 140 (50 doubled verbs, 50 "in his eating", 40 if-and) went blind to a
second, stronger model. This is simulated judging too: a model, not a person, did this check. The
two models agreed on 95 percent of the hits (kappa 0.90). But the bar was that at least 80 percent
of a rule's hits be the real construction, and the second model found fewer than that for every
rule:[[ref:data/lab/translation/whats_left.json]]

| Rule | Hits read | Real, second model | Share |
| --- | --- | --- | --- |
| Doubled verb | 50 | 39 | 78% |
| "In his eating" | 50 | 31 | 62% |
| If-and | 40 | 3 | 8% |

The doubled verb misses by one hit. The other two miss clearly.

**A better if-and rule.** The first if-and rule stopped at the first ", and" it met, and it treated
quoted speech inside the condition ("if he say unto the earth, Thou shalt go back") as a second main
clause. The new rule reads past both, and allows "and behold" and a noun subject. It finds all eleven
of the book's cited cases that read "and" in 1830, where the old rule found four. It keeps the
written examples right, with one exception: it also fires on a made-up near miss, "if he would go,
and they would not let him, he stayed", where the "and" opens a second condition. No word rule can
tell those apart. At Peterson's ten Genesis places, the King James and Young still write "then" or
nothing.[[ref:data/lab/translation/whats_left.json]]

Then it was measured where it matters. At every place where the Hebrew Bible has if-and, 230 of them,
the King James verse has the English shape in 12 (5 percent) and Young's in 20 (9 percent). Over
whole texts the rule fires at almost the same rate in the King James Old Testament, Young and
Ainsworth: 0.69, 0.78 and 0.73 times per 10,000 words. And read by the models, almost none of those
hits is the real thing: the first model passed 2 of 42 in the King James, 5 of 47 in Young and none of
12 in Ainsworth, and the second model passed 1 of a sample of 50.[[ref:data/lab/translation/whats_left.json]] With a rule that finds every one
of the book's cases, the answer is the same as before. The most literal translators of Hebrew into
English did not write if-and. The King James was not alone in dropping it.

**A third construction: casus pendens.** Hebrew often sets a noun phrase first and picks it up again
with a pronoun: "The woman whom thou gavest to be with me, she gave me of the tree" (Genesis 3:12).
Grammarians call it casus pendens. A Hebrew database with the clauses marked (the ETCBC's, freely
offered for research) lists 1,291 of them. At those places the King James keeps the English shape in
104 (8 percent), so it does mostly drop it. But Young keeps it no more, 94 places (7 percent).[[ref:data/lab/translation/whats_left.json]]

Over whole texts the English rule fires everywhere, and mostly wrongly. Read by the first model, 28
of 60 sampled hits in Ainsworth are real, 13 of 60 in the King James, 15 of 60 in Young, and 0 of 60
in *The Late War*. On those readings Ainsworth has the construction at 3.8 times the King James rate
and Young at 1.1 times. Ainsworth alone would carry it past the first bar. But the second model,
reading a sample of 50 hits blind, found the real construction in only 3. The two models agreed only
moderately on these new features (kappa 0.62).[[ref:data/lab/translation/whats_left.json]]

**The check again.** For the book to be scored, at least three constructions had to pass: kept by a
literal translator at three times the King James rate, dropped by the King James, and with at least
80 percent of the rule's hits real on the second reading. None passed the last part. The doubled verb
came closest (78 percent). So the check fails again, and the book is still not scored.[[ref:data/lab/translation/whats_left.json]]

**What it means, and what it doesn't.** Their examples check out, almost to the verse. The book does
contain these constructions. The question is what they show.[[ref:data/lab/translation/result.json]][[ref:data/lab/translation/result_marc_only.json]][[ref:data/lab/translation/step1_v2.json]]

- The constructions people usually cite are King James English. Other translators from Hebrew rarely
  use them, and Bible-style imitators use most of them as much as the book does. They show the book's
  closeness to the King James Bible, which no reading disputes, and they fit every reading equally.
- Where the book goes past the Bible, as with "it came to pass" at seven times the rate, it behaves
  like the imitators, who also overshoot. Joseph Smith's Book of Moses does the same. On the tight
  view this is the style of the English that was given; on the 1820s reading it is an imitator's
  emphasis. The count does not choose between them.
- If-and is the one construction that could separate the readings, since the King James does not
  have it. But even the most literal English translators of Hebrew almost never wrote it, and a rule
  that finds all of the book's cases confirms this: at 230 Hebrew if-and places, Young writes it in 9
  percent. So there is nothing to measure the book's eleven cases against. That cuts both ways.
  Nothing here shows an imitator would write it, and nothing shows a translator would.
- The test of constructions the King James removed could not be built to its own standard. With a
  second reading, no word rule found the real construction often enough, and casus pendens, the third
  candidate, is kept by Young no more than by the King James.

So this test does not show the book reads like a translation, and it does not show it doesn't.
With the evidence used here, the Hebraism argument cannot be separated from King James style. One
more limit: the copy of Young's translation used is probably his revised edition of 1898, not the
1862 first edition.

### Spoken or written? (BOM-106)

**The claim.** Everyone who was there said the Book of Mormon was spoken aloud to scribes. William
Davis argued in 2020 (*Visions in a Seer Stone: Joseph Smith and the Making of the Book of
Mormon*) that the text itself shows the habits of a practised oral performer. His main example is
"laying down heads", a preacher's technique of the time: announce an outline, then expand each
point on the spot. Davis argues that Joseph Smith learned it from the preaching and schooling
around him.

**The logic.** Speech made up in the moment is not like writing. It repeats itself, leans on
set phrases, uses fewer different words, restarts ("I say", "or rather"), and runs clause after
clause together. Writing that has been composed, revised and then read aloud keeps the marks of
writing. So if the Book of Mormon reads like speech, its words were put together as they were
spoken. If it reads like writing, they were composed before they were spoken, whoever composed
them.

**What each reading expects.** For Latter-day Saints, the source was a record written on plates,
and Joseph Smith dictated its translation. Writers on the believing side differ on how. On a
"tight" view, he read English words he was shown, so the English was formed before he spoke it,
and the text could read like composed writing. On a "loose" view, he put what he received into his
own words as he went, which would give it some marks of speech. The book also holds many speeches
and sermons within its story, which could carry spoken features either way.

For readers who take the book as written in the 1820s, Davis's reading expects the marks of
composition in the moment: formula, repetition, an outline announced and filled in. A reading in
which Joseph worked from a written draft expects the marks of writing.

**Their way first.** Davis gives examples, not a rate. His "heads" passages have not been checked
one by one here. One simple version can be counted: numbered heads, such as "firstly ... secondly"
(see below). The broader question, whether the text reads like speech, needed something nobody had
built: speech from the period to compare with.

**What I added.** The best record of spoken English from the period: witnesses' answers from
212 sessions of the Old Bailey court in London, taken down in shorthand as they spoke (the Old
Bailey Corpus); 139 other trials reported the same way; and 17 sermons taken down by shorthand
writers in the pews. On the other side, printed sermons and ordinary written prose. I counted 25 marks of
speech in 1,000-word pieces (short words, few different words, repeated phrases, "did", "that",
restarts like "I say" and "or rather", and others) and trained a simple score on them. Zero is the
middle of the written texts and one is the middle of the spoken ones. All punctuation was stripped
first, since the original manuscript has virtually none. The scribes wrote "&" for "and", and the
reader counts it as "and".

**The check.** The score had to tell speech from writing on pieces it had not been trained on: put
a spoken piece above a written one at least 85 times in 100. It did, 96. The hard case was a
sermon taken down from the pulpit against a sermon written for print. The bar was 75. It got 76,
which just clears. One more rule was set before the book was scored: if the King James Bible or
the Bible-style imitations scored as speech, the score would only be reading Bible manner, and the
answer would be "cannot tell" whatever the book did.

**The result.**[[ref:data/lab/spoken/result.json]]

| Text | Score |
| --- | --- |
| Old Bailey testimony | 1.09 |
| **Book of Mormon, 1830** | **0.88** |
| Book of Mormon, original manuscript | 0.72 |
| Joseph Smith's Book of Moses | 0.65 |
| Joseph Smith's revelations | 0.57 |
| Trials taken in shorthand | 0.50 |
| King James Bible | 0.46 |
| Joseph Smith's letters in his own hand | 0.33 |
| Sermons taken in shorthand | 0.32 |
| Late Henry James (dictated) | 0.26 to 0.33 |
| Bible-style imitations (middle) | 0.17 |
| Translations | 0.10 to 0.27 |
| Printed sermons | 0.04 |
| Scott's dictated novel | 0.02 |
| Milton, *Paradise Lost* (dictated) | -0.43 |

<!-- fig:bom106_scores -->

By the rule set in advance, the Book of Mormon reads like speech. It scores higher than anything
except courtroom testimony, well above the Bible, and far above the imitations of the Bible. Every
main narrator does (Nephi 0.98, Jacob 0.81, Mormon 0.85, Moroni 1.07), and the book's sermons
score about the same as its narration (0.82 against 0.90). The original manuscript, with its own
spelling, scores 0.72; the printed text of the same passages 0.86. Both are on the spoken side.
Taking the "and" marks out changes nothing (0.95).

One internal comparison is telling. The chapters of Isaiah that the book quotes score 0.44, about
where the King James Bible itself sits. The rest of the book scores twice that.

Davis's heads, counted the simple way: the book announces numbered points 0.03 times per 1,000
words. Printed sermons do it 0.19 times. On that narrow version the book does it less than
written sermons do. That does not test his fuller claim, an outline announced in plain words and
then filled in That needs his passages; see below.

**What lifts the score.** Mostly repetition and formula: few different words, the same four-word
phrases coming round again, "that", "did", and short words. "I say" is in fact common in the
book, as in "I say unto you": about once in every 1,000 words, and three and a half times per
1,000 in its sermons. But the score gives it almost no weight, because the courtroom witnesses who
anchor the spoken side hardly ever say it; it is a preacher's phrase, not a witness's.

**What it means, and what it doesn't.** By this measure the Book of Mormon reads more like speech
than anything else tested except courtroom testimony, and far more than the Bible or its
imitators. What lifts it is mostly repetition and formula, not the slips of talk. And dictation
alone does not produce the score: Milton, Scott and Henry James dictated books that score as
writing.

So the score does not measure whether a text was dictated; the book was dictated by every
account. It measures whether the text was put together the way people talk, in the moment,
leaning on formulas. On that the Book of Mormon sits with the talkers. That fits Davis's reading,
and it fits a "loose" believing reading in which Joseph Smith voiced the translation in his own
words as he went. It sits less easily with a reading in which a finished English text, composed
beforehand by anyone, was read out: the dictated novels and Milton show that reading out composed
writing keeps it sounding written.

There are limits on how far that goes. The marks that lift the score are also simply marks of
this book's style. It has nearly the narrowest vocabulary of the dictated books (see "Other books
that were dictated or 'received'"), and its "did" and "that" ("it came to pass that", "did go")
are features some scholars read as older English rather than as speech (see "The grammar of the
1500s"). The King James Bible sits at 0.46, just under the line drawn at 0.5, so the score does
read part of the Bible's manner; by the threshold that best splits speech from writing in the
check, two-thirds of the Bible's pieces would count as spoken. And the check passed narrowly on the
case that matters most, sermons against sermons. The score tells courtroom talk from print far
better than it tells preached speech from print. The three parts below test those limits.

**Taking out repetition and "did".** The obvious objection is that the score is mostly
counting a formulaic, archaic style, which the book shares with the Bible. So I fitted the score
again without the four marks that carry it: the rate of new words, repeated four-word formulas,
repeated recent phrasing, and "do/did". The check still passes without them (speech against
writing 0.95; sermons taken down against printed sermons 0.79).[[ref:data/lab/spoken/whats_left.json]]

| Fit | Marks | Book of Mormon | King James Bible | Bible-style imitations (middle) | Book piece above a Bible piece |
| --- | --- | --- | --- | --- | --- |
| All marks | 25 | 0.86 | 0.46 | 0.17 | 87 in 100 |
| Without repetition and "did" | 21 | 0.59 | 0.29 | 0.09 | 80 in 100 (77 to 83) |
| Without "that" as well | 20 | 0.43 | 0.22 | 0.11 | 73 in 100 (70 to 76) |
| With 11 more short-hand sermons | 25 | 0.81 | 0.43 | 0.15 | 87 in 100 (84 to 89) |

The last column is the chance that a random 1,000-word piece of the book scores above a random
piece of the Bible, with its 95 percent range. The first row is the full score fitted again on
today's 1830 table (one opening paragraph of Mormon has since been reclassed as body text), which
puts the book at 0.86 rather than 0.88.[[ref:data/lab/spoken/whats_left.json]]

<!-- fig:bom106_refits -->

So the lead over the Bible survives. Without repetition and "did", the book falls from 0.86 to
0.59, which is no longer "like speech" by the rule set in advance; it is in between. The Bible
falls too, to 0.29, and the book still scores above a Bible piece four times in five. Taking "that" out as well brings the book to 0.43 and the Bible to 0.22; the gap
narrows but stays clear of chance.[[ref:data/lab/spoken/whats_left.json]] So a good part of the
book's distance from print comes from the marks it shares with an archaic, formulaic style, and
the rest comes from the marks that remain. One detail goes the other way: the original manuscript, without those
marks, scores 0.77, above the printed 1830 text of the whole book.[[ref:data/lab/spoken/whats_left.json]]

**More sermons taken down as spoken.** The weak part of the check was the sermon pair: 17 sermon
books taken down in shorthand, from 13 preachers. I searched the Internet Archive for every book
of 1700 to 1830 whose title says it was taken in short-hand or verbatim, kept the ones the
original title rules count as sermons, and left out any already in the library. That gave 11
more: Henry Sacheverell (1715), David Williamson (1720), the Quaker collection *The harmony of
divine and heavenly doctrines* (1723), Thomas Story (1738 and 1744), Jonah Thompson (1745),
Stephen Crisp (1761), Benjamin Kidd (1767), George Whitefield's *Eighteen sermons* (1771), the
1775 *Sermons preached by several of the people called Quakers*, and William Walker (1777). With
them the spoken sermons come from 20 preachers instead of 13, and the sermon pair goes from a
thin 0.76 to 0.85. Nothing else moves much: the book 0.81, the Bible 0.43, the imitations
0.15.[[ref:data/lab/spoken/whats_left.json]]

**A second reading of the sorted list.** The labelled sets were sorted by rules on the title
alone: a book whose title says it was "taken in short-hand" and calls itself a sermon went to
the spoken sermons, and so on. Nobody had checked the sorting. A model, not a person, did this
check: Claude Sonnet read every one of the 569 books, with its title, year and a 250-word
excerpt, and put it in one of five classes without seeing the rule's answer; Claude Opus did
the same, separately (simulated judging by an AI model). Sonnet agreed with the title rules on
95 percent of the books and Opus on 94 percent; the two models agreed with each other on 96
percent (kappa 0.94).[[ref:data/lab/spoken/whats_left.json]]

| Set (by title rule) | Books | Sonnet's reading agrees | Opus's reading agrees | Both readers disagree |
| --- | --- | --- | --- | --- |
| Sermons taken in shorthand | 17 | 17 | 17 | 0 |
| Trials taken in shorthand | 139 | 133 | 131 | 5 |
| Printed sermons | 200 | 188 | 190 | 9 |
| Other written prose | 200 | 192 | 185 | 5 |

Where both readers disagreed with the rule (19 books), I took those books out and fitted the
score again. The check still passes (speech against writing 0.96, the sermon pair 0.78), and the
book stays where it was: 0.87, the Bible 0.45.[[ref:data/lab/spoken/whats_left.json]] The
sorting by title was good enough; its mistakes do not move the result.

**Davis's heads, on his own passages.** Davis's 2016 dissertation, the free forerunner of his
book, names his own examples of an outline laid down and then filled in: the prefaces of 1 Nephi
and Helaman, the heading of the Record of Zeniff, Limhi's summary of his people's history
(Mosiah 7:20-28) and Alma's prediction of the Nephites' end (Alma 45:11). I used them as the
known answer for a count: two models read 1,000-word excerpts, blind, and said whether each lays
down an outline (simulated judging by an AI model). The count was to stand only if the first
reader saw an outline in at least four of Davis's five passages.

It did not, twice. The first wording asked for an outline that the text then takes up; Claude
Sonnet found it in the two prefaces and nowhere else among Davis's five (Claude Opus found three,
adding the Zeniff heading). The second wording, written after that miss, asked for any list or
summary of points or events given as a guide, taken up or not. Sonnet found 9 of 10 fresh
examples, sermons opening their numbered heads, but still only the two prefaces among Davis's
five.[[ref:data/lab/spoken/heads.json]] So the readers find heads where a text numbers them, and
find Davis's prefaces, but they do not read Limhi's summary or Alma's prediction as outlines. A
reader of one excerpt cannot know that a summary is filled in chapters later; only a reader who
knows the whole book sees those passages as heads. By the rule set in advance, the rates from
both readings are not a result. For the record they put the book (13 and 20 percent of excerpts
in the second reading) below printed sermons (48 and 32) and about level with written prose (18
and 22).[[ref:data/lab/spoken/heads.json]] The readers agreed only moderately with each other
(kappa 0.55).

That is the limit of this count: Davis's embedded summaries can only be judged by a reader who
holds the whole book in mind.

### The Isaiah chapters and Adam Clarke (BOM-122)

**The claim.** The Book of Mormon quotes about a third of the book of Isaiah: 420 verses, most of
them whole chapters (Isaiah 48 and 49 in 1 Nephi; 50, 51 and the start of 52, and 2 to 14, in
2 Nephi; 53 in Mosiah; 54 in 3 Nephi). Most of the wording is the King James Bible's, word for word. But not all
of it. Some words are dropped, some added, some changed.

In 2025 Colby Townsend argued that some of those changes come from Adam Clarke's commentary on the
Bible ("Early Nineteenth-Century Biblical Scholarship and the Production of The Book of Mormon",
*Journal of the Bible and its Reception* 12, pages 57 to 84). Clarke was a Methodist scholar whose
commentary on the whole Bible came out in parts between 1810 and 1826 and was widely reprinted in
America. Kent Jackson replied the same year (*Interpreter* 66, pages 131 to 150) that none of
Townsend's cases shows any dependence on Clarke.

**Why it would matter.** A commentary like Clarke's prints the King James text with notes under
it. Where scholars thought the King James got a verse wrong, the note says so and offers a better
reading, often from Bishop Robert Lowth's new translation of Isaiah (1778) or from Hebrew
manuscripts. Townsend's argument runs like this: if the Book of Mormon's changes to Isaiah land
where Clarke's notes propose a change, and in the direction he proposes, then the person
dictating had Clarke open, and the changes were made in English in the 1820s. In his own words, he
is "convinced, based on the evidence, that Smith was dictating the text of Isaiah out of Clarke's
commentary" (p. 66). The idea that a Bible was open during the dictation of these chapters is not
only a critics' idea. Townsend notes that Latter-day Saint scholars H. Grant Vest and Sidney Sperry
argued for something like it in the twentieth century.

**What each reading expects.**

- *The book as an ancient record, translated.* The Isaiah chapters stand for an older copy of
  Isaiah, on the brass plates. On a *tight* view of the translation, where the English was given
  word for word, the changes reflect that older text. They have no reason to follow an English
  commentary, though some might agree with the ancient manuscripts a commentary also cites. On a
  *loose* view, where Joseph Smith put the meaning into his own words, using the familiar King
  James wording, the changes could carry some of his own phrasing. Even then, nothing predicts that
  they would follow Clarke more than any other commentary.
- *The book as written in the 1820s.* The changes were made in English by someone revising the
  King James text. If that person worked from a commentary, the changes should match that
  commentary's notes more often than they match other commentaries. If not, the changes would be
  his own, matching no particular book.

So the test is not whether Clarke ever agrees with the book. Any commentary will, sometimes. It is
whether Clarke agrees more often than other commentaries of the time, and more often than chance.

**Their way first.** Townsend works by close reading. He discusses twelve passages and ties eleven
to Clarke. For the twelfth, "ships of the sea" at Isaiah 2:16, he points to Wesley's notes and
others, not Clarke. He gives no counts: not how many of the book's changes he checked against
Clarke, how many matched, or how another commentary would have done. He does make one testable
claim: that he could not find these phrases "in any other commentaries for the passages in Isaiah
of the English-speaking world prior to 1830" (p. 64). He used the 1825 New York printing of
Clarke, the same printing I used, with two later New York printings for the verses my scan of it
garbles (more on that below). Jackson's reply answers the same eleven passages one by one.

I looked up each of his examples in the results below. Across the twelve passages he names 25
changes. Eighteen of them are short enough to line up word by word with the King James text; the
rest are long additions, or paraphrase too free to line up.

| Isaiah | What Townsend says Clarke has | What I found | Jackson's reply |
| --- | --- | --- | --- |
| 11:6 (2 Ne 30:12) | "then shall the wolf" | Clarke's note does not argue for it; other works 0 of 10 | "then" is added in four other places too |
| 11:4 (2 Ne 30:10) | cross-references | a 40-word addition; outside a word-by-word test | it's Nephi's own comment |
| 50:2 (2 Ne 7:2) | "their fish is dried up" | Clarke's note: no. Other works 0 of 8 | in the book the waters dry up, not the fish |
| 2:10, 19, 21 | a line Clarke restores to verse 10 | verse 10's addition is too long to line up; "shall smite them" at 19 and 21: Clarke no, other works 0 of 11 each | no words in common |
| 2:12-14 | cedars mean princes, hills mean kingdoms | "upon all the nations": Clarke no, other works 0 of 11 | no shared wording |
| 2:16 | Townsend says not Clarke | too long to line up | not discussed |
| 9:3 | "thou hast increased their joy" | **Clarke yes; the other eleven works all no** | Clarke reads "its joy", which isn't the same as dropping "not" |
| 14:3-4 | "in that day" | Clarke's note: no. Printed at this verse in 2 older books, of 1669 and 1682 | "in that day" is common in Isaiah |
| 14:32 | "the ambassadors of nations" | Clarke's note: no. "Messengers of the nations" is printed at this verse in 16 books before 1830 | the plural is the commoner phrase |
| 48:11 | "my name be blasphemed"; first person | Clarke's note: no. Other works 0 of 6 | one shared pronoun |
| 49:1 | "O ye distant lands" | the verse itself is unchanged; the new words sit before it | same point |
| 29:11 | "I cannot read it; for it is sealed up" | 2 Nephi 27 rewrites Isaiah 29 too freely to line up | "read it" comes after a long insertion |

Judged by the one change Townsend ties to Clarke in each passage: Clarke's note argues for the
book's reading in 1 (9:3); it does not in 6 (11:6, 50:2, 2:12-14, 14:3, 14:32, 48:11); 4 are outside what a word-by-word test can line up (11:4, 2:10,
49:1, 29:11); and Townsend himself credits 1 to other books (2:16). At the 18 changes that line up,
the other eleven commentaries were asked 171 times whether their note argues for the book's
reading, and said yes 0 times.

His page 64 claim does not hold for two examples. "In that day" at 14:3 is printed at that verse in
Arthur Jackson's *Annotations upon Isaiah* (1682) and in a book of 1669 by Increase Mather.
"Messengers of the nations" at 14:32 is in 16 books before 1830, Catholic Douay Bibles and Matthew
Henry among them.

Isaiah 9:3 is the one example that stands. The King James reads "Thou hast multiplied the nation,
and not increased the joy"; the Book of Mormon drops the "not". Clarke's note argues for exactly
that, following Lowth and the Hebrew manuscripts collated by Kennicott and De Rossi. The Hebrew
text itself has a well-known written-and-read pair at this word: it is written "not" but
traditionally read "to it". So the reading without "not" is both an ancient one and one Clarke
printed.

**What I added.** One commentary checked alone cannot answer the question. So I lined up every
quoted verse against the King James text and listed every change: 552 of them, in 263 of the 420
verses.

One thing shows at once. It is not new, but it is stark. Of the King James words the book changes
or drops, 30 percent are words the King James translators printed in italics, the words they
supplied to make the English read. Of the words the book keeps, 2 percent are italic. Critics,
David Wright among them, have read this as the mark of someone revising the English text, who would naturally see the
italic words as the weak points. Readers who take the translation as real answer that the italic
words are exactly the ones not in the Hebrew, so they are where an older text would be expected to
differ. The pattern fits both, and this test does not separate them.

Then two tests. The first asks about wording: is each change printed, at its verse, in any of the
252,431 books in the library printed before 1830? To know what a match is worth, I also made up
changes the Book of Mormon does not make and searched for those too. A book that rewords Isaiah
freely will "match" made-up changes by accident, and the made-up changes measure how much. The
second asks about ideas: does the note at that verse, in Clarke and in eleven other commentaries
and annotated Bibles, argue for the book's reading? An AI model reads each note and answers yes or
no (simulated judging). This is the part that fits Townsend's claim, since most of his examples are
about what Clarke's note argues, not about shared words.

**The check, for the wording search.** Lowth's Isaiah was the known answer. Given Lowth's own
changes as if they were the Book of Mormon's, the search had to put other printings of Lowth at
the top, find real changes far more often than made-up ones, and the made-up changes had to turn
up anywhere in the library less than 10 percent of the time.

**When it failed, and what changed.** The first two parts passed easily: the top six books in the
library were all printings of Lowth. The third part missed: 13.5 percent of the made-up changes
turned up somewhere. The reason was length. Short made-up strings are ordinary English: about half
of Lowth's made-up changes of four words were found somewhere, and almost none of six words or
more. With a quarter of a million books, a short phrase will match
something. So the bar was measuring how common a phrase is, not whether the search finds a source.

Three changes followed, made before the Book of Mormon was searched. Each reading was widened to at
least six words. Each book was judged against its own rate of made-up matches, not the library's.
And words merely split or joined ("for ever" and "forever") count as spelling, not as changes. On
the check again, the top six books were the six printings of Lowth, the best with 3,533 real
matches and no made-up ones, and 6 percent of made-up changes turned up anywhere. It passed.

**The result, by wording.**[[ref:data/lab/reruns/isaiah_variants/result_v2.json]][[ref:data/lab/reruns/isaiah_variants/result_judged_v2.json]]

| | Book of Mormon's real changes (523) | Made-up changes (1,080) |
| --- | --- | --- |
| Found in Clarke's commentary | 2 | 4 |
| Found in any printing of Lowth | 13 | 4 |
| Found in some book somewhere | 36% | 17% |
| Found nowhere | 333 | |

Clarke matches 2 real changes and 4 made-up ones. That is chance. Ranked by real matches net of
made-up ones, he comes about 3,300th in the library. His two matches are small: "in the generations
of old" dropped, and "briers" spelled "briars", which 45 books share.

No other single book stands out either. The best does 16 of 523: a *Complete Family Bible* of 1785
and an annotated Bible of 1796. Old commentaries such as William Day on Isaiah (1654) follow. About
two thirds of the changes are in no book I hold.

For comparison, 60 sermons of the 1820s went through the same steps, using their own quotations
of Isaiah. Their changes are in print 71 percent of the time, against 36 percent for the Book of
Mormon's. Preachers who misquote Isaiah mostly misquote it the way others already had. Most of the
Book of Mormon's changes are in no earlier book.

<!-- fig:bom122_found -->

**The check, for reading the notes.** Before any answer counted, the model had to say no to 200
made-up readings (bar 90 percent) and yes to 76 readings that a note prints word for word (bar 80
percent). It said no to all 200 and yes to 63 of the 76, 83 percent. It passed.

**A design problem in the notes, and the fix.** The questions are asked where a work prints the
verse, found by its King James wording. Clarke's scan garbles that wording at many verses: "lorp"
for "lord", page-margin dates dropped into the middle of a line, "zt" for "it". So on the first
pass Clarke was asked about only 237 of the book's changes, while the other works were asked about
397 to 484 each. Four of Townsend's main examples (11:6, 14:3, 14:32, 48:11) were among those
missed. To fix it, Clarke's verse is found by overlapping runs of three words, so one broken word
does not hide it. That found 191 of the 286 missing places. The same question went to the same
model at those places, with 20 made-up readings mixed in; it said no to all 20.

That still left 95 changes at verses the 1825 scan prints too badly to find, and no other copy of
that volume is in the library. So I went looking for another scan. The Internet Archive has the
same commentary's Isaiah volume in two later New York printings by the Methodist publishers, of
1843 and 1846, both with clean text. Clarke died in 1832, so these printings came after him, but
the notes are his. I read them only at the verses the 1825 scan hides, with the same verse-finder
and the same question. The 1843 printing found 66 of the 95, the 1846 printing 7 more: 73 in all.
Twenty new made-up readings went in at each printing, and the model said no to all 40.[[ref:data/lab/reruns/isaiah_variants/result_clarke_gap2.json]]

That left 22 changes, at eight verses, unreadable in all three scans. A fourth scan turned up on
the Internet Archive: the London printing of 1839 (Tegg), whose volume 2 holds Isaiah, scanned by
the Digital Library of India, twice. The first of those two scans found all 22. The same question
went to the same model, with 40 more made-up readings across the two scans; it said no to all 40,
and no to all 22 of the book's changes.[[ref:data/lab/reruns/isaiah_variants/result_clarke_gap3.json]] So every one of the book's 523 changes has
now been put to Clarke's note.

**The result, by reading the notes.** All questions were answered.

| | Notes read | Argue for the book's reading |
| --- | --- | --- |
| Clarke | 523 | 13 (2.5%) |
| The other eleven, together | 4,754 | 93 (2.0%) |

Clarke ranks third of the twelve works.[[ref:data/lab/reruns/isaiah_variants/result_clarke_gap3.json]] A gap that size in his favour would arise by
chance about one time in four (p = 0.25).[[ref:data/lab/reruns/isaiah_variants/result_clarke_gap3.json]] Each time I could read more of his notes, he
moved up a little, then stopped: tenth on the first pass, with only the verses his scan prints
cleanly (2 of 237); sixth with the repaired verse-finder (9 of 428); third with the two later New
York printings (13 of 501); still third with the London printing (13 of 523). He never came
first.
The best is the annotated Bible of 1796, at 17 of 445, and a second annotated Bible is just ahead
of him at 12 of 423.

<!-- fig:bom122_notes -->

Of Clarke's thirteen yeses, one is 9:3. The rest are small: "briars" for "briers", "honorable" for
"honourable", "inhabitants" for "inhabitant", "iniquities" for "iniquity", "astonished" for
"astonied", "wo" for "woe is", "sack cloth" for "sackcloth and", "a" for "an", and four little
words dropped or added. None of those is one of Townsend's examples. At his four examples that the
first pass missed, the model read Clarke's note and said no each time: the King James wording is
there, but the note does not argue for the book's change.

**A second reading of the yeses.** Every yes above was one model's reading. So a second, larger
model (Opus, where the first was Sonnet) read again, blind, all 106 notes the first model had
called yes, mixed with 106 it had called no, drawn at random. This is a check by a model, not by
a person. The two agreed fairly well: Cohen's kappa 0.58, where 1 is full agreement and 0 is
chance.[[ref:data/lab/reruns/isaiah_variants/result_second_reading.json]] The second model never turned a no into a yes (0 of 106), but it confirmed
only 62 of the 106 yeses.[[ref:data/lab/reruns/isaiah_variants/result_second_reading.json]] It was stricter about small changes of form. Of Clarke's 13,
it confirmed 7: Isaiah 9:3, and six changes of spelling or number ("briars", "honorable",
"inhabitants", "iniquities", "astonished", "a" for "an"). It said no to "wo" for "woe is",
"sack cloth", "shew" added, "also" added and "it is" dropped, and was unsure about "it" dropped at
14:27.[[ref:data/lab/reruns/isaiah_variants/result_second_reading.json]] With its answers in place of the first model's on those 212 notes, Clarke has 7
yeses of 523 and the other eleven 55 of 4,754. Clarke ranks fifth, and a gap like his would arise
by chance about two times in five (p = 0.42).[[ref:data/lab/reruns/isaiah_variants/result_second_reading.json]] Isaiah 9:3 stands under both readings.

**Against the ancient witnesses.** Clarke aside, there is a question that bears on the two
readings more directly. If the book's Isaiah stands for an older Hebrew text, some of its changes
should agree with the oldest witnesses to Isaiah we have: the Greek translation of the Septuagint,
made two centuries or more before Christ, and the Great Isaiah Scroll from Qumran (1QIsa^a), copied
about 100 BC. If the changes were made in English in the 1820s, they should agree with those
witnesses no more than chance and the nature of English allow.

I used each witness in English, since the question compares readings in English: the Septuagint
in Sir Lancelot Brenton's translation of 1844, and the scroll in Fred P. Miller's word-for-word
translation, which marks where the scroll differs from the standard Hebrew text. I tried Charles
Thomson's 1808 Septuagint first, since it is older and already held, but its scan has lost most of
its verse numbers, and a finder that placed each verse by meaning put only 83 percent of them in
the right order, short of the 90 percent I had set. So Brenton's numbered text took its place.[[ref:data/lab/reruns/isaiah_variants/witnesses_located.json]]

For each of the book's 523 changes, a model saw the King James verse, the one point where "a
second English text" differs, and the same verse in the witness. It was never told the second text
was the Book of Mormon. It answered whether the witness sides with the second text, with the King
James, or with neither (simulated judging by an AI model). Beside each real change went a made-up
one of the same kind: the same words changed, dropped or added at a verse of Isaiah the book does
not quote. The check came first: at documented places where each witness differs from the Hebrew
behind the King James (Isaiah 40:6 "and I said" in the Septuagint; 1:15 "and your fingers with
iniquity" in the scroll), the model had to say the witness sides with the second text, and for the
made-up changes it mostly had to say it does not. It did: 9 of 9 and 10 of 10 documented
readings, and 93 and 90 percent of the made-up changes not sided with.[[ref:data/lab/reruns/isaiah_variants/result_witnesses.json]]

Three of the book's changes the Septuagint sides with, as both readers below read them:

| Isaiah | King James | Book of Mormon | Septuagint (Brenton) |
| --- | --- | --- | --- |
| 53:12 (Mosiah 14:12) | "he bare the sin of many" | "he bare the sins of many" | "he bore the sins of many" |
| 6:11 (2 Nephi 16:11) | "And he answered, Until" | "And he said, Until" | "And he said, Until" |
| 9:3 (2 Nephi 19:3) | "and not increased the joy" | "and increased the joy" | "which thou hast brought down in thy joy" (no "not") |

At 9:3, the example that stood for Clarke, the scroll goes the other way: in Miller's English it
keeps the "not".[[ref:data/lab/reruns/isaiah_variants/result_witnesses.json]]

The witnesses did side with the book's changes more often than with made-up ones:

| | The book's changes | Made-up changes | Webster's 1833 revisions |
| --- | --- | --- | --- |
| Septuagint (Brenton): witness sides with the change | 75 of 428 (17.5%) | 24 of 351 (6.8%) | 33 of 231 (14.3%) |
| Great Isaiah Scroll (Miller): witness sides with the change | 82 of 493 (16.6%) | 42 of 433 (9.7%) | 85 of 272 (31.3%) |

Against made-up changes the gap is clear (p = 0.000004 for the Septuagint, 0.001 for the
scroll).[[ref:data/lab/reruns/isaiah_variants/result_witnesses.json]] But reading the yeses showed why I could not stop there. Many were changes of
English form: "has" for "hath", "wo" for "woe is", a word like "doeth" dropped. A made-up change moves an
edit to a place where it may not fit; a real change was chosen to read well where it stands. So
any sensible revision of the King James English might agree with a modern English rendering of a
witness more often than a misplaced edit does. I added a control after seeing the result, and
label it so: Noah Webster's 1833 revision of the King James Bible, which modernises its English
("unto" to "to", "mine" to "my", "which" to "who") with no ancient source behind it. 300 of
Webster's Isaiah changes, spelling apart, went through the same question, mixed in blind.[[ref:data/lab/reruns/isaiah_variants/witnesses_webster.json]]

On this first reading, Webster's changes do as well as the book's. The Septuagint sides with 14.3
percent of them, against the book's 17.5; a gap that size would arise by chance about one time in
six (p = 0.17). The scroll in Miller's English sides with 31 percent of Webster's, almost twice
the book's share.[[ref:data/lab/reruns/isaiah_variants/result_witnesses.json]] The commonest of those yeses is "to" for "unto". The first reader was
counting a modern translation's modern English as agreement, though it had been told to ignore
style.

**A second, stricter reader.** So a second model (Opus; the first was Sonnet) read again, blind,
every one of the 341 questions the first had answered "sides with the change", mixed with 341 it
had answered otherwise. This is a check by a model, not by a person. The two readers agreed only
moderately (kappa 0.34): the second turned down two thirds of the first one's yeses, confirming
118 of 341, and turned only 3 of the 341 others into yeses.[[ref:data/lab/reruns/isaiah_variants/result_witnesses.json]] It turned down most of the
modern English: of Webster's 118 yeses, it kept 12. Counting only the changes both readers say the
witness sides with:

| Both readers agree the witness sides with the change | The book's changes | Made-up changes | Webster's 1833 revisions |
| --- | --- | --- | --- |
| Septuagint (Brenton) | 49 of 428 (11.4%) | 19 of 351 (5.4%) | 9 of 231 (3.9%) |
| Great Isaiah Scroll (Miller) | 29 of 493 (5.9%) | 9 of 433 (2.1%) | 3 of 272 (1.1%) |

Now the book's changes stand above both controls, for both witnesses (above Webster's, p = 0.0005
for the Septuagint and 0.0006 for the scroll).[[ref:data/lab/reruns/isaiah_variants/result_witnesses.json]] What are they? Mostly two kinds of small
change. One is number: "the sins of many" for "the sin of many" (53:12), "transgressions" (53:8),
"iniquities" (53:6), "precepts" (29:13), "nations" (14:32, 49:7), "eyes" (13:18), found in both
witnesses or in one. The other is "and": the book adds or keeps an "and" where the King James has
none, as at 3:14, 29:18, 48:4 and 50:2. Hebrew joins clauses with "and" far more often than the King
James English does, and the Septuagint follows it.[[ref:data/lab/reruns/isaiah_variants/result_witnesses.json]]

How to read that is the open question, and the two readers' disagreement is part of the answer.
On the ancient-record reading, number and "and" are just the small points where an older Hebrew
text would show through an English rendering. On the 1820s reading, the book's own English is full
of "and", so an English writer who added "and" and made nouns plural by habit could land on the
same small points more often than a misplaced made-up edit does. The made-up changes
are the same edits moved elsewhere, and they agree less, which is some evidence that the book's
changes fall where the witnesses differ, not just that its habits are common. But the result rests
on the stricter reader, whose reading the first reader shares only in part, and the control that
would separate the two readings best, an English revision of Isaiah made with the book's own
habits but no ancient source, is not one I have.

<!-- fig:bom122_witnesses -->

**What it means, and what it doesn't.** By wording and by reading the notes, Clarke's commentary
is no closer to the Book of Mormon's Isaiah than other commentaries of the time, and no single book
is a source for the changes. Every one of the book's changes has now been put to Clarke's note, in
one scan or another, and he still does not stand out; under a second model's reading he stands out
even less. Townsend's case comes back as one real example, Isaiah 9:3, not a pattern; Jackson's
reply is borne out on the examples a word-level test can line up. Most of the book's changes are
in no earlier book at all, unlike the misquotations in 1820s sermons. For the 1820s reading, this
means that if the changes were made in English, they were not made by following Clarke, or any
one commentary I hold. For the believing reading, nothing here points to a commentary; the
agreement at 9:3 is with a reading that also has support in the Septuagint and the Hebrew
tradition, so it fits either account.

The ancient witnesses give a mixed answer. Read loosely, they side with the book's changes no more
than with Webster's modernising of the English, and the test separates nothing. Read strictly,
counting only changes of sense, they side with about one in nine of the book's changes (the
Septuagint) or one in seventeen (the scroll), more than with made-up changes and more than with
Webster's. Those agreements are small, mostly number and "and", the points where Hebrew differs
from King James English. That is what an older text behind some changes would produce; it is also
what an English writer with the book's own habits could produce, and this test cannot tell those
two apart. So the strict result is the one an older text predicts and not the one plain English
modernising predicts, but it does not rule out an English writer's own habits, and it rests on a
reading that two models share only in part.

What the test does not reach: the five passages that are about ideas rather than words (11:4,
2:10, 2:16, 49:1, Isaiah 29), and the strong tilt of the changes toward italic words, which both
readings explain. And the witnesses were read in English translations, by a model: a translation
smooths over some differences, so agreements in the Greek and the Hebrew themselves that do not
survive into English are out of its reach.


### Can the scripture voice be subtracted out? (BOM-100)

**The claim.** This one is not anybody's published argument. It is a question about the tools the
first study used, and it decides how much weight its main finding can bear.

**Why it matters.** The first study found that, of the eight people usually proposed, the writing
nearest the Book of Mormon is Joseph Smith's revelations. One of its main tools was the author
model: a language model tuned on one person's writing, which then scores how naturally a new
passage reads to it. A passage that reads easily to Joseph Smith's model and less easily to the
others counts toward him.

The two-voices test (BOM-105) showed the weak spot. Scripture voice is so strong that it can swamp
the person. A model tuned on someone's letters can fail to recognise their scripture, and two
scripture-voice texts can look alike just because they share the voice. If the book is close to
the revelations partly because both are in that voice, the closeness says less about a person than
it seems to.

The idea tested here: score each author model not against the plain, untuned model, as the study
did, but against a model of scripture voice in general, tuned on Bible-style books by other people.
Whatever an author model adds beyond the voice should be the person.

**What each reading expects.** Neither reading predicts anything about this test, because it does
not touch the Book of Mormon. It asks whether a tool can do a job. Its stakes are for the first
study's finding, which both readings can accept: Latter-day Saints because the revelations and the
book came through the same prophet, others because one man wrote both. If subtracting the voice
worked, the finding could be tested again with the voice taken out, and a closeness that survived
would point at a person rather than a register. If it does not work, the finding stays as it is:
real, and not able to tell voice from person.

**Their way first.** Here "their way" is the study's own scoring. Before changing anything, I ran
the study's rule on the same six writers, the same passages and the same author models as the
two-voices test, with the plain model in the slot where the new reference would go. It gave back
the earlier numbers exactly. So any difference below comes from the reference and nothing else.

**What I tried.** A scripture-voice reference, tuned on equal shares of nine Bible-style books
printed before 1827 by people outside the six writers: *The Late War*, *The First Book of
Napoleon*, the *Chronicles of Andrew*, Dodsley's *Chronicle of the Kings of England* and others.
It got exactly as much training as each author model, at both amounts the two-voices test used. A
second version left out only the writer being tested and used everyone else's scripture voice.
Thirteen reference models in all.

**The check.** Here the test is its own check, because the answers are known. Each writer's
scripture passages go to the six models of ordinary writing, and the right writer has to come out
on top. Chance is 17 to 20 percent. To count as working, the new scoring had to beat the study's
rule at both amounts, with the gap clear of zero, and not lose ground on passages in the same voice.
That was written down before anything was trained.

**One thing the arithmetic decides.** The study's rule asks which author model fits a passage
best. Subtracting the same reference from all of them cannot change which one wins. So for that
rule, the reference could never matter. It can only matter where scores are compared from one
passage to another, which the study does when it puts each model on its own scale. That is where it
was measured.

**The result.** It does not help.[[ref:data/lab/two_voices/result_voice_reference.json]][[ref:data/lab/two_voices/result_voice_reference_converged.json]]

| Amount of training | Study's rule: right writer found across the voice | With the voice subtracted | Leaving out only the writer tested |
| --- | --- | --- | --- |
| Small | 28.5% | 28.0% | 29.0% |
| Four times larger | 70.5% | 70.3% | 72.7% |

Every difference sits inside its own range of error, which runs across zero. Writer by writer the
reference moved people both ways: Joanna Southcott's scripture passages found her more often,
Richard Snowden's less. Passages in the same voice were not harmed.

There was also a decoy step. Take a writer's own model out of the line-up and see whether the
other models still confidently claim that writer's passages. They did, 73 to 100 percent of the
time, under every scoring. The tool still accepts a writer who is not on the list at all, which is
the first study's "none of these" problem again.

**A reference trained in full.** The first references were tuned on a pinch of text, the same
small amount as the author models. If the pinch was the reason they failed, a reference trained
properly should do better. So one more was tuned on the study's placebo writers who died before
1827 (Ezra Stiles, Thomas Reader, Jacob Ilive and Richard Brothers), about 115,000 tokens against
the 2,000 and 8,000 of the first ones, until it stopped improving, at the third pass through the
text. It was also run on the first study's 55-author benchmark, to see whether it costs anything on
ordinary authors. Before that run, the code gave back the published 55-author numbers exactly (0.857
raw, 0.849 scaled) with the reference switched off.

| | Study's rule | Fully trained reference | Difference (95% range) |
| --- | --- | --- | --- |
| Across the voice, small amount | 0.285 | 0.239 | -0.047 (-0.104 to +0.016) |
| Across the voice, larger amount | 0.705 | 0.663 | -0.042 (-0.083 to +0.004) |
| 55 authors, full list | 0.849 | 0.846 | -0.003 (-0.028 to +0.019) |
| 55 authors, 12 similar names | 0.886 | 0.891 | +0.005 (-0.005 to +0.017) |

<!-- fig:bom100_reference -->

More training made it, if anything, slightly worse at seeing a writer across the voice. It costs
nothing on ordinary authors, so it is not broken; it just does not do the job. (The reference reads
text in lower case with King James phrases dropped, like the two-voices passages, while the
55-author scores were made on the original text, so that comparison mixes two forms of the same
passages.)

**What it means, and what it doesn't.** A scripture-voice reference does not take the voice out,
at any amount of training tried. Two other things stand. The author models do carry a person
across voices far better than chance, about 70 percent at the larger amount. And how much each
model is trained matters far more than anything done to the reference: 28 percent against 70.
That instability, also seen in the two-voices test, is the part that needs fixing.

For the first study's finding, this leaves things where they were. The book's closeness to the
revelations cannot be cleaned of the voice by this method, so it remains what BOM-105 found it to
be: a real closeness that the tools cannot split into voice and person. It neither strengthens nor
weakens any reading of where the book came from.

It does not show that no reference could work. These references were built mostly from
eighteenth-century political satire in Bible style, not from revelation. Only the smallest model
size was tried. The Book of Mormon was not touched, because the check said no.

**Later phase.** A reference built from writers in revelation voice rather than satire, at a larger
model size.

### Can a model be trained to ignore the voice? (BOM-101)

**The claim.** Like BOM-100, this is a question about the first study's tools, not a published
argument. It is the other half of the same idea.

**Why it matters.** The first study's other main tool was the style encoder: a model that turns a
passage into a fingerprint of its writer, so that passages by the same person land close together.
It found the Book of Mormon's nearest writing among the usual candidates to be Joseph Smith's
revelations, and in a search of 23,872 authors it put those revelations first or second at every
setting. The two-voices test (BOM-105) showed why that is hard to read: scripture voice pulls
scripture voice together, for every writer measured. An encoder that partly fingerprints the voice
will pair the book with any text in that voice.

The idea: train the encoder against the voice. Show it pairs where one person writes in two
registers, a sermon and a letter, a history and a poem, and teach it those are the same. Show it
pairs where different people write in the same register, and teach it those are different. It
should learn to keep the person and drop the register.

**What each reading expects.** As with BOM-100, neither reading predicts anything here, because the
Book of Mormon is not scored. The stakes are for the first study's finding. If an encoder that
ignores the voice still put the book beside the revelations, the closeness would point at a person:
the person who produced the English of both, which the 1820s reading and the "loose" view of
translation both take to be Joseph Smith, and the "tight" view does not. If such an encoder put
the book elsewhere, the closeness would have been the voice. The first step is to build an encoder
that can do the job, shown on writers whose answer is known.

**Their way first.** The baseline is the two encoders the study already has. Before training, I
reran both on the six writers of the two-voices test and on the study's "none of these" check. The
second encoder gave 0.955 on "none of these", the number already published for it, so the measuring
stick was the same one.

**What I tried.** First, the pairs. The library gave 50,968 candidate pairs of one author's books in
two different registers. Every pair where one book contains the other had to go, or the encoder
would learn to match copied text rather than a person. The library's own list of duplicates removed
none; a rule on titles removed 1,261; a check for long runs of shared words removed 4,343, mostly
collected "Works" volumes holding another of the author's books, and extracts and reprints under new
titles (Hopkins's *Exposition of the Ten Commandments* against his *Works*, for example). The plan
set a bar of 5 percent for what the list and the title rule could miss; they missed 8.7 percent, so
they would not have been enough alone. The text check was part of the plan from the start and
catches them, so all three rules were used together.

That left 45,364 pairs from about 4,500 authors. Training started from the second encoder and ran
for eleven hours on the Mac. Joanna Southcott and Elias Smith were kept out of the new training so
they could be tested on.

**The check.** Three conditions, written before training. The new encoder had to find the six
writers across their two voices better than both old encoders, with the difference clear of zero.
It had to keep finding writers within one voice. And on library authors it had never seen, it had
to match people across registers at least as well as the second encoder.

**The result.**[[ref:data/lab/two_voices/result_voice_encoder.json]][[ref:data/lab/two_voices/result_voice_encoder_more.json]][[ref:data/lab/two_voices/voice_encoder_727/coverage_episodes_voice.json]]

| Measure | First encoder | Second | New |
| --- | --- | --- | --- |
| Six writers, found across their two voices | 0.700 | 0.749 | 0.735 |
| Held-out library authors, across registers | 0.801 | 0.809 | 0.796 |
| "None of these", all books | 0.954 | 0.955 | 0.954 |

It met none of the three, so it was not pointed at the Book of Mormon. It also got slightly worse on
its own practice set from the first saved snapshot and never recovered. The best snapshot was the
least trained one, after 250 of 1,600 steps.

**Two leads, and a test of them.** Two things leaned the other way, both noticed after the rule had
already said no. On the four writers no encoder had trained on, the new one did a little better,
0.71 against 0.66, mostly through Joseph Smith: his letter passages matched against everyone's
revelation-voice writing went to his own revelations 93 percent of the time, against 69. And on 62
known books written across genres, it accepted fewer false matches, 43 percent against 67. Against
that, Southcott got worse: her letter passages went to her own scripture half the time, down from
0.83.

Four writers is too few to trust a lead, so I looked for more people who wrote in both voices,
under the two-voices test's rules unchanged: at least 5,000 words in each voice, the two voices
separable, and never trained on by either encoder. Three qualified:

- **Ellen G. White:** her visions of 1858, and the plain chapters of her 1860 autobiography.
- **Andrew Jackson Davis:** his trance lectures of 1847, and *The Magic Staff* of 1857.
- **William Blake:** *Jerusalem*, which he said was dictated to him, and his own letters.

Richard Brothers missed, with only 3,745 words of visions; 39 other names are listed with the
reason each was left out. Nothing was retrained; the saved snapshots simply read the new writers.

On the seven writers neither encoder had seen (Joseph Smith, Wroe, Trapnel, Snowden, White, Davis,
Blake):

| Encoder | Found across the voice (95% range) |
| --- | --- |
| Second encoder | 0.73 (0.68 to 0.77) |
| New, best snapshot (250 steps) | 0.70 (0.64 to 0.75) |
| New, fully trained (1,600 steps) | 0.67 (0.60 to 0.73) |
| First encoder | 0.66 (0.60 to 0.72) |

<!-- fig:bom101_steps -->

The lead was four writers' worth of luck. With seven, the second encoder is ahead, and no snapshot
of the new one beats it. The second encoder is especially good on the three new writers, 0.88.

**The whole library.** One last row was held back: the full library search, on the 727 books whose
authors are known, with the new encoder in place of the second. Every unit of the library was read again
with the new encoder. The question is how often each book's true author comes first, or in
the top ten, out of 23,872 authors:

| Books | Author first: second encoder → new | In the top ten |
| --- | --- | --- |
| All 727 | 27.4% → 26.5% | 54.9% → 53.2% |
| Author's other writing in another genre (212) | 11.8% → 11.8% | 36.8% → 34.4% |
| Same genre (403) | 38.0% → 37.5% | 67.7% → 67.0% |
| Sermons and devotional books (98) | 28.6% → 27.6% | 54.1% → 52.0% |

<!-- fig:bom101_library -->

Training against the voice was meant to help the cross-genre row above all. It did not move first
place at all, and lost a little in the top ten. Across almost every row the new encoder is level or
slightly behind.

**What it means, and what it doesn't.** At the size trained here, teaching an encoder to ignore the
voice did not help: not on six writers, not on seven, and not on the whole library. So there is
still no tool, in this project or the first study, that can separate a person from the voice they
write in. The first study's finding that the book sits nearest the revelations stands as found,
and stays unable to say whether that closeness belongs to a person or to the voice. It favours
neither reading of the book.

It does not show that such training cannot work. Eleven hours on the Mac is about 2 percent of the
training the second encoder had, with 15 decoy writers in each batch instead of 63. And the
library's labels hardly hold the case in point. "Religious" there means sermons; almost no author
has both a Bible-style book and an ordinary one. Only three of the 45,364 pairs had a Bible-style
book in them.

**Later phase.** A full-size run, about five hours on a rented GPU (roughly 15 to 20 dollars),
with training pairs built around writers who wrote in scripture voice and in an ordinary one.
Every snapshot is kept.

### The 131 correspondences (BOM-112)

**The claim.** In 2019 Bruce and Brian Dale ("Joseph Smith: The World's Greatest Guesser",
*Interpreter*) went through Michael Coe's textbook *The Maya* and found 131 statements about the
ancient Maya that, in their judgement, the Book of Mormon gets right. They also found 18 things Coe
says the Maya lacked that the book has. Each match got a weight of 2, 10 or 50 to one, by how
specific it was and how little was known of it in 1830; each miss got 50 to one the other way.
Then they multiplied them all. Starting from odds of a billion to one in favour of fiction, they
reported odds against fiction of a number with 111 zeros. They also scored two control books
themselves: Spalding's manuscript (19 matches, 21 misses) and *View of the Hebrews* (15 matches, 9
misses).

**The logic.** If Joseph Smith made the book up in 1829, every detail that matches the Maya is a
lucky guess, and lucky guesses multiply: a hundred of them in a row would be very unlikely. So the
more matches, and the more specific, the less likely fiction becomes. The argument has two weak
joints, and critics have pressed both. The weights are a matter of judgement. And the items are not
separate guesses: "had kings", "kings were hereditary" and "some kings were wicked" are not three
independent pieces of luck. A third question was never asked: how many of the 131 would a book
known to be fiction get?

**What each reading expects.** If the book is an ancient Mesoamerican record, it should match the
Maya list far better than other books do, including other books about ancient kingdoms. On the
Heartland reading, which puts the book in North America, the Maya are the wrong comparison, and
many matches would be expected to be general features of any ancient kingdom rather than Maya ones.
On the nineteenth-century reading, most matches should be things common to any long story of
kings, wars and cities, and comparable books of the 1800s should score close to the Book of Mormon
once they are read as carefully.

There is one more expectation, shared by believers. The book says its people came from Jerusalem,
so a believer expects some Near Eastern features in it. A Bible-like score on the list fits that
reading as well as it fits an author who knew the Bible.

**Their way first.** The paper is open access, so all 149 items were keyed from its appendices,
with each item's weight, category and page. Coe's book is not among the sources here, so every Coe
statement is as the Dales quote it. Their sum comes back as printed, 1 in 10^111, once two small
features of the paper are followed. In the military category their summary counts 3, 5 and 4 items
at the three weights, where their own list of twelve has 3, 4 and 5. And the headline rounds a
middle step before the last multiplication. From their items exactly as listed, the result is about
five times stronger. The arithmetic is honest. The question is what it rests on.

**What I tried first: one assumption at a time.** It rests on the weights and on independence. So
I changed one assumption at a time and watched the headline. The column is the odds that the book
is fiction: a tiny number favours an ancient origin, a number above one favours fiction.

| Change | Odds of fiction |
| --- | --- |
| As they published | 1 in 10^111 |
| Every weight capped at 2 to 1, for and against | 1 in 10^25 |
| Matches capped at 2 to 1, misses left at 50 | about even |
| Drop the items also true of the Bible's world (39 of 131 left) | 1 in 10^11 |
| Drop the items true of most farming kingdoms anywhere (75 left) | 1 in 10^58 |
| Drop both, and the unclear ones (8 left) | 10^29 the other way |
| Count each of their six categories once | 400,000 the other way |

<!-- fig:bom112_swing -->

The answer swings across 140 powers of ten, in both directions, on choices arithmetic cannot
settle. If the items are treated as fewer independent observations, the result shrinks fast, and
it crosses even odds at about ten truly independent items. The swing is the finding.

**A second coding of the Bible's world.** Which items are "also true of the Bible's world" was
first coded by the model that built this test, from its own knowledge, by a written rule: yes if
the King James Bible states the feature or it was a commonplace of the ancient Near East; no if
neither; unclear if only partly. It marked 92 of the 131 yes. Two other models then coded the same
131 items by the same rule, each on its own, without seeing the first coding or each other's. Eight
items with plain answers were mixed in unmarked (war chariots and circumcision are biblical; cacao
money and llamas are not), and both got all eight right. This is simulated: models coded the items,
not people.[[ref:data/lab/setting/dale_checklist/bible_world.json]]

| Coder | Yes | Unclear | No | Agrees with the first coder on yes or not | Kappa | Odds of fiction, the Bible's items dropped |
| --- | --- | --- | --- | --- | --- | --- |
| First coder (the model that built the test) | 92 | 30 | 9 | (itself) | (itself) | 1 in 10^11 (39 items left) |
| Second model (sonnet) | 102 | 21 | 8 | 115 of 131 | 0.69 | 156 to 1 the other way (29 left) |
| Third model (opus) | 101 | 27 | 3 | 110 of 131 | 0.59 | about 1 in 8 (30 left) |

The two new coders agree with each other on 114 of 131 (kappa 0.63).[[ref:data/lab/setting/dale_checklist/bible_world.json]]
So the coding is fairly stable: the readers agree well beyond chance, and both new ones find a few
more biblical items than the first. But the row it feeds is not stable. Ten more items dropped
take the odds from 1 in 10^11 to about even. Dropping only the items all three call biblical leaves
47 and gives 1 in 10^20; dropping any item one of them calls biblical leaves 20 and gives 10^11 the
other way.[[ref:data/lab/setting/dale_checklist/bible_world.json]] Once the shared items are set
aside, what is left is a few dozen items, and the result depends on which few dozen.

**What I added: the same list, applied to other books.** The real test is the one the Dales did
only for their own two controls. Apply the same 131 items, by the same standard, to books known to
come from the 1800s: *View of the Hebrews*, Spalding's manuscript, *The Late War*, Snowden's
Bible-style history of the Revolution, *Chronicles of Eri*, and the Bible's own histories (Joshua
to Esther). All reading here is simulated: a model reads, not a person.

**The check.** Before a model judges any control, it has to reproduce the Dales on the Book of
Mormon itself: find at least three quarters of their 131 matches, and three quarters of their 18
misses.

The first design gave the reader three passages per item, found by keyword. It found 70 of the 131
matches, 53 percent. A sample of the items it missed, read against the whole book, showed why: for
9 of the 10 looked at closely, the book does state the thing, and the passage was not among the
three found. The king-men. Benjamin consecrating his son king. Reformed Egyptian. "Little timber
upon the face of the land." The miss was the search, not the reader.

The second design added the five passages closest to each item in meaning. On eight items whose
stating passage was known, it had to show the passage for at least six. It showed four. The rest
were far down the list of the book's 4,536 passages by meaning. That says something about the Dales' list. Many of its items are not stated in any one
sentence. They are shown through names and events, and no passage search reaches them.

So the third design reads every book whole. Each text is cut into sections of at most 12,000
words, 23 for the Book of Mormon, and the model reads every section against every item. The
standard says plainly that a feature can be described through named people, places or events, not
only by a general statement. Two guards were added, because 23 sections give each item 23 chances
to be accepted. Twenty made-up items in the same style, which the book does not contain (blowguns,
llamas, hammocks, a sign for zero, knotted-cord records), are mixed in unmarked, and at most 2 may
be accepted anywhere. And a second, stronger model rereads three sections, and the two readers have
to agree well beyond chance.

It passed. The reader found 107 of the Dales' 131 matches (82 percent, against a bar of 75) and
all 18 of their misses, the things Coe says the Maya lacked that the book has. It accepted none of the 20 made-up items. The two
readers agreed on 421 of 447 section-and-item pairs, a kappa of 0.73 against a bar of 0.6.

**The result.** Six books, read the same way by the same reader, with the same made-up items mixed
in. Every one rejected all 20 made-up items, so every one is compared. The score is the Dales' own:
multiply their odds for every item a book has.[[ref:data/lab/setting/dale_checklist/result.json]]

| Book | The Dales' 131 items it has | Their rarest items (1 in 50) | Dales' odds, as a power of ten |
| --- | --- | --- | --- |
| Book of Mormon | 107 | 44 | -125 |
| King James historical books (Joshua to Esther) | 88 | 31 | -95 |
| *Chronicles of Eri* (1822) | 63 | 21 | -69 |
| *View of the Hebrews* (1825) | 56 | 20 | -64 |
| Spalding's manuscript | 51 | 21 | -57 |
| *The Late War* (1816) | 29 | 9 | -32 |
| Snowden, *American Revolution* (Bible style) | 29 | 9 | -30 |

<!-- fig:bom112_counts -->

No control reaches the Book of Mormon. It has more of the Dales' items than any other text, and
the gap in their arithmetic is 30 powers of ten to the nearest. Leaving out the chapters that quote
the Bible changes almost nothing (105 items, -123). The second reader agreed well on every control
(kappa 0.65 to 0.83) but the King James histories, where agreement fell just under the bar (0.59).

Two things sit beside that. The Dales scored two of these books themselves: Spalding at 19 items
and *View of the Hebrews* at 15. Read the same way as the Book of Mormon, they have 51 and 56, about
three times as many. And the King James histories, which are not about the Americas at all, have 88
of the 131 "Maya" items, and 31 of the 52 the Dales rate rarest, against the Book of Mormon's 44. Before the reading, the
rule was set that if the Bible matched the rare items at a rate near the Book of Mormon's, the
"rare" label carries little weight. It matches about 70 percent as many.

**A second list, drawn from ancient Israel.** Is the Book of Mormon's lead about the Maya, or
would a long Bible-style book about kings, wars and cities lead on any list of ancient-society
features? To ask that, I drew a second list the same size and shape from a scholar's survey of
ancient Israel: Edward Day, *The Social Life of the Hebrews* (1901, public domain). A model read
Day section by section and wrote down every feature of Hebrew society he states, as a general line
in the Dales' style ("Concubinage is common." "Warriors gird on swords." "White asses are ridden by
the rich."). That gave 851 lines, merged into 524 distinct features. From those, 131 were drawn by
seed in the Dales' six categories and counts. One difference from the Dales is deliberate. They
kept the statements the Book of Mormon matched; a list kept that way puts the book first by
construction. This one was drawn without looking at any of the books it scores.[[ref:data/lab/setting/dale_checklist/israel.json]]

The seven books were then read exactly as before: same reader, same sections, same 20 made-up items
mixed in, same second reader. All of it is simulated: models read, not people.

**The check: missed.** Before reading, I set a positive control. The King James histories are a
direct source on ancient Israel, so they had to carry at least three quarters of the list. They
carry 90 of 131, 69 percent.[[ref:data/lab/setting/dale_checklist/israel.json]] Every book rejected all 20 made-up items, and the second reader
agreed well on the Book of Mormon's sections (kappa 0.87). But the list missed its own control. Day
draws on the law and the prophets as much as on the histories, and much of what he describes
(laws of inheritance, purity rules, the clan's customs) is not in Joshua to Esther. A list the
Bible's own histories carry only two thirds of is not a clean measure of "ancient Israel" for this
purpose. The rule set in advance was to report the counts and not interpret them, and that rule
is kept.

| Book | Israel list (of 131) | Maya list (of 131) |
| --- | --- | --- |
| King James historical books (Joshua to Esther) | 90 | 88 |
| Book of Mormon | 44 | 107 |
| Book of Mormon, without the Bible-quotation chapters | 39 | 105 |
| *Chronicles of Eri* (1822) | 39 | 63 |
| Spalding's manuscript | 23 | 51 |
| *View of the Hebrews* (1825) | 17 | 56 |
| *The Late War* (1816) | 11 | 29 |
| Snowden, *American Revolution* (Bible style) | 10 | 29 |

<!-- fig:bom112_israel -->

These are the counts, read the same way for every book.[[ref:data/lab/setting/dale_checklist/israel.json]] The order of the books is nearly the
same on both lists. What the check failure means is that the Israel column cannot be read as a
measure of how "Israelite" each book is, so it cannot settle whether the Book of Mormon's lead on
the Maya list is specific to the Maya.

**A third list, drawn from the King James histories themselves.** A list a source does not carry
cannot test anything, so I drew one that its source must carry: features of the people's life
taken from the King James histories (Joshua to Esther) themselves. A model (Opus) read the
histories in their 18 reading sections and wrote down every feature of the people's society,
land, religion, warfare and crafts that each section states or shows, as general lines in the
Dales' style, naming no person, people or place. That gave 1,171 distinct features after merging.
From those, 131 were drawn by seed in the Dales' six categories and counts, again without looking
at any of the books it scores.[[ref:data/lab/setting/dale_checklist/kjv_list.json]] Some of the
lines, side by side with the Dales':

| The Dales' Maya list | The list from the King James histories |
| --- | --- |
| Capital or leading city-state dominates a cluster of other communities | The people ask for a king to be like neighbouring nations. |
| Some subordinate city-states shift their allegiance | Vassal kings swear loyalty to an overlord and rebel, especially when he dies. |
| (kept because the Book of Mormon matched it) | (drawn without looking at any scored book) |

The seven books were read exactly as before: same reader (Sonnet), same sections, same 20
made-up items mixed in, same second reader (Opus). All of it is simulated: models read, not people.

**What each reading expects.** If the Book of Mormon's lead on the Maya list is something it would
show on any list of an ancient kingdom's features, it should lead the 1800s books by about as much
here. If the lead is about the Maya list in particular, it should not. Set in advance: the Maya
lead is "more specific to the Maya" only if the Maya lead minus this list's lead stays above zero
across 2,000 resamples of the items. Neither result separates an ancient record from an 1820s
book: a people out of Jerusalem and an author steeped in the Bible both predict Israelite features.

**The checks: passed.** The King James histories carry all 131 items (the bar was 75 percent;
here it mostly checks the reader, which has to find in the source what was drawn from it). Every
book rejected all 20 made-up items. The second reader agreed on the Book of Mormon's sections with
a kappa of 0.69 (bar 0.6).[[ref:data/lab/setting/dale_checklist/kjv_list.json]]

**The result.** The counts, beside the two earlier lists:[[ref:data/lab/setting/dale_checklist/kjv_list.json]]

| Book | King James list (of 131) | Day's Israel list (of 131; missed its check) | Maya list (of 131) |
| --- | --- | --- | --- |
| King James historical books (Joshua to Esther) | 131 | 90 | 88 |
| Book of Mormon | 42 | 44 | 107 |
| Book of Mormon, without the Bible-quotation chapters | 40 | 39 | 105 |
| *Chronicles of Eri* (1822) | 38 | 39 | 63 |
| *View of the Hebrews* (1825) | 30 | 17 | 56 |
| Snowden, *American Revolution* (Bible style) | 22 | 10 | 29 |
| Spalding's manuscript | 21 | 23 | 51 |
| *The Late War* (1816) | 19 | 11 | 29 |

<!-- fig:bom112_kjvlist -->

On a list drawn blind from an ancient kingdom's own histories, the Book of Mormon has 42 items and
*Chronicles of Eri* 38. Its lead over the best 1800s book is 4 items, 3 percent of the list. On the
Maya list it is 44 items, 34 percent. The difference, 31 points, has a 95 percent range of 17 to
43 points, above zero, so by the rule set in advance the Maya lead is more specific to the Maya.[[ref:data/lab/setting/dale_checklist/kjv_list.json]]
The Book of Mormon has a third of what the histories carry, among them "The people ask for a king
to be like neighbouring nations", "Royal decrees cannot be altered" and "Sieges last for years and
cause famine". *Eri* has others the book lacks: land divided among tribes by lot, child kings ruling
under a regent. Fifty-one of the items are in the histories alone, none of the other six books.

Two cautions sit beside that. First, the two lists were not made the same way. The Dales kept the
statements from Coe that the Book of Mormon matched; this list was drawn without looking. A list
kept for matching puts the book well ahead by construction, so part of the Maya lead may be the
keeping, not the Maya. What this test does show is that on a list nobody chose for the book, it is
barely ahead of *Eri*. Second, the second reader agreed less well on two controls (*View of the
Hebrews*, kappa 0.32; Spalding, 0.40); no bar was set for the controls, and their counts are the
first reader's.[[ref:data/lab/setting/dale_checklist/kjv_list.json]]

**What it means, and what it doesn't.** On the Dales' own list, read fairly, the Book of Mormon is
first and the Bible's histories second. No other book read here comes close. That part of their
claim survives a fair control, and it is the part a Mesoamerican reading predicts. On a list drawn
blind from the Bible's own histories, the book's lead over the 1800s books nearly vanishes (42 to
*Eri*'s 38), so the size of its lead belongs to the Maya list, and perhaps to how that list was
kept. Three things
limit what it can show. Most of what the list measures is shared with the Bible: a long book in
Bible style about kings, wars and cities starts far up the scale, and that fits both an author
steeped in the Bible and a people who came from Jerusalem. The controls the Dales used were scored
about three times too low. And multiplying odds treats the items as independent, which they are
not (a book with kings has courts and taxes), so the powers of ten overstate every book, the Book
of Mormon included. What remains is a ranking, not a probability. Which items count as biblical
is itself soft: three models agree on most of them, yet ten items either way swing the Dales'
odds across even. All of it is models' reading, checked against made-up items and a second model,
not a person's. Whether each item is a fair
reading of Coe is untested here.

### The anachronism tally (BOM-113)

**The claim.** Since 1830, critics have pointed to things in the Book of Mormon that seem out of
place in the ancient Americas: horses, steel, wheat, silk, chariots, and over two hundred more.
Matthew Roper's 2025 study (*Interpreter*) gathers every such criticism and gives each a status. He
reports that 174 of 226 have since been confirmed, 31 partly confirmed, and 21 not. He also reports
a trend: of the items raised by 1844, 7 were confirmed by then; by 1965, 36; by 2024, 174. The list
of problems shrinks as archaeology goes on.

**The logic.** If the book is an ancient record, things that looked wrong in 1830 should keep
turning up as knowledge grows, and the list of problems should shrink. If it was written in the
1820s, the problems should stay. Roper's tally and trend are offered as evidence of the first. The
argument depends on what "confirmed" means. A thing can be attested in Mesoamerica in the book's
own centuries, or somewhere in the Americas at another time, or only in the Old World, or by
reading the word as something else (the "horse" that may have been a deer or a tapir). Those are
very different kinds of confirmation. And a tally means little without a control: how would books
known to come from the 1800s, set in antiquity, do on the same list?

**What each reading expects.** On the believing reading, many of the book's things should be
attested in its own setting and period. For a reader who places the book in Mesoamerica, that means
Mesoamerica between about 600 BC and AD 421, the span of the book's main story. For a Heartland reader it means eastern North America
in the same centuries, and for some, the Great Lakes alone. Both are asked below. How a confirmation is counted also
depends on the view of the translation. On a "loose" view, in which the English is the translator's
own, a familiar word standing for an unfamiliar thing is expected, and confirming "horse" by a deer
is fair. On a "tight" view, in which the words themselves were given, it is harder to accept.

On the nineteenth-century reading, the book's things come from the Bible and the writer's own
world. They would be attested somewhere, in some sense, as easily as the things in any other book
of the 1800s set in antiquity. But they should rarely be attested in the book's own setting and
period.

So the useful comparison is two-sided: confirmation in the strict sense against confirmation in
the loose sense, and the Book of Mormon against books of the 1800s read the same way.

**Their way first.** Roper's introduction and nine chapters are open access, and his list was keyed
from them. His headings hold 227 items, not 226, with 175 confirmed. The extra item is a
"confirmed", and the paper does not show which. His charts by date do not quite match his headings
either: the chart for 2024 has 213 labels, and the charts for 1844 and 1965, read from the images,
give 101 of his 102 items and 164 of his 168, with three items in both the confirmed and
unconfirmed columns. None of this changes the picture, and nothing was altered to make it fit.

**What I did.** Two questions his tally never asked. First: is "confirmed" just "is in the Bible"?
A sword is easy to confirm. Second: a control. How do books of the 1800s set in antiquity do on the
same list?

**The check.** Before counting anything, the counter had to find words planted in text: 113 of
113. It had to find horses and chariots in the King James Old Testament (138 and 172), maize in the
Mexican native texts (168), and no New World word anywhere in the King James Bible (none). All
passed. The counter reads the 1830 spellings ("firy darts", "breast-plates", "bellowses"), and no
form was added or removed because of a control book's count.

**Is "confirmed" just "in the Bible"? No.**

| | Confirmed by his count | Not confirmed |
| --- | --- | --- |
| Item is named in the King James Bible | 86 | 21 |
| Item is not | 26 | 11 |

Bible things are confirmed 80 percent of the time and the rest 70 percent. That difference is what
chance gives (p = 0.25). Being biblical does not explain his confirmations.

What his own headings do show is where confirmations are thin. For 59 items the heading says what
kind of evidence he means. Those he ties to the New World are confirmed less often than the rest:
2 of 6 that he places "in Book of Mormon times", and 20 of 34 where he names the New World but no
period. Against that, 9 of 10 Old World items are confirmed, and all 8 he confirms by reading the
word as something else. For the other 168 the heading does not say, and that needs a reader.

**The controls, as words.** 144 of his items can be counted as words. A nineteenth-century book set
in antiquity uses 30 to 60 percent of them.

| Book | Share of his items that appear in it |
| --- | --- |
| *View of the Hebrews* (1825) | 58% |
| Mathews, *Behemoth* (1839, mound builders) | 58% |
| *The Late War* (Bible style, War of 1812) | 48% |
| *Chronicles of Eri* (1822) | 44% |
| *Book of Jasher* (1751) | 42% |
| Snowden (Bible style, the Revolution) | 39% |
| Spalding's manuscript | 38% |
| Hale, *Genius of Oblivion* (1823) | 31% |

The two Bible-style books about their own day are decoys. If they scored as high as the books set
in antiquity, the count would be following Bible diction, not setting. They do. So word counts
alone cannot answer the question; whether those books' horses and steel would count as "confirmed"
by Roper's standard is a judgment about evidence, and that needs a reader.

**The reader.** A model (simulated judging) read every item in the passages where the book uses it
and said where and when that thing is attested: in Mesoamerica in the book's period, in the
Americas at another time or place, only in the Old World, nowhere, or that the question does not
apply. It also answered a looser question: is it attested anywhere before the book's period ends,
in any sense of the word? Before it read Roper's items it had to code 12 things whose answer is not
in dispute: maize, cacao, turkey and jaguar in ancient Mesoamerica; llama and potato in the
Americas but elsewhere; wheat, war chariots and silk in the Old World only; gunpowder, the
telescope and movable type nowhere before AD 421. It got all 12.

Writing down the scoring rule before any answers came back showed a flaw in the control questions.
They asked about Mesoamerica for every book, but Spalding's manuscript and *Behemoth* are set in
the Ohio country, and *Eri* and *Jasher* in the Old World. Asking whether Spalding's things are
attested in Mesoamerica is a harsh test for a book that never claims to be there. So the controls
were asked twice: once against Mesoamerica, and once against each book's own claimed region and
period. Both are reported, and neither replaces the other.

**The result: Roper's items.** Roper's tally "holds strictly" if at least three quarters of his
confirmed items are coded as attested in Mesoamerica in the book's period.[[ref:data/lab/setting/anachronisms/judged.json]]

| Roper's items | Mesoamerica, in period (strict) | Attested somewhere, some sense (loose) |
| --- | --- | --- |
| The 175 he calls confirmed | 54 (31%) | 148 (85%) |
| The 31 he calls partly confirmed | 2 (6%) | 19 (61%) |
| The 21 he calls not confirmed | 0 | 14 (67%) |

His tally holds only under the loose rule: 85 percent of his confirmed items pass it, but only 31
percent pass the strict one, far below three quarters. The most common code for his confirmed items
is "Old World only" (60 of 175), and 39 more are coded as not things at all, mostly names and
phrases. The loose rule is generous: it passes two thirds of the items Roper himself calls not
confirmed.

By topic: animals, 28 of 28 pass loosely and 3 strictly; metals, 16 of 16 loosely and none
strictly. Customs and "other" things do best on the strict rule (41 and 33 percent). By when the
criticism was first raised, the newest are confirmed most, as Roper says.

<!-- fig:bom113_era -->

**The result: the controls, read the same way.** The same reader coded 209 things from five books
of the 1800s set in antiquity. Each is compared with the book's 144 countable items, of which 20
percent pass strictly and 82 percent loosely.

| Control book | Loose, book's scale | Strict, Mesoamerica | Strict, its own claimed region |
| --- | --- | --- | --- |
| Spalding's manuscript | 89%, same | 32%, same | 30%, same |
| Mathews, *Behemoth* | 93%, same | 35%, higher | 40%, higher |
| Hale, *Genius of Oblivion* | 80%, same | 20%, same | 33%, same |
| *Chronicles of Eri* | 91%, same | (not set in the Americas) | 61%, higher |
| *Book of Jasher* | 83%, same | (not set in the Americas) | 76%, higher |

"Same" means Fisher's test finds no difference at the 0.05 level. Under the loose rule every
control is confirmed as often as the Book of Mormon; Spalding's story comes out at 89 percent
against the book's 82. On the strict rules the controls do as well or better. The two Old World
books do much better on their own region, because swords, kings and goats really are attested in
ancient Ireland and Israel.

<!-- fig:bom113_controls -->

**A second reader.** Every code above is one model's. So a second, different model answered the
same 239 questions blind, without seeing the first model's answers. This is simulated: a model
checked the codes, not a person. It also got all 12 known items right. The two agree on the five-way
code for 175 of Roper's 227 items (kappa 0.69), on the strict yes or no for 207 (kappa 0.77), and on
the loose yes or no for 215 (kappa 0.83).[[ref:data/lab/setting/anachronisms/second_reading.json]]

The item asked most about the two places where the first reader could have been too quick. Of
the 85 items it coded "Old World only", the second reader also put 68 there, moved 10 to the
Americas at another time or place, and 6 to Mesoamerica in the book's period. Of its 181 loose
yeses, the second reader kept 176, including all 33 of the generous ones, on items Roper himself
calls only partly or not confirmed.[[ref:data/lab/setting/anachronisms/second_reading.json]] Kappa is not a fair measure inside these groups, because
one reader gives a single answer throughout, so the counts are given instead.

| Roper's 175 confirmed items | First reader | Second reader |
| --- | --- | --- |
| Mesoamerica, in period (strict) | 54 (31%) | 53 (30%) |
| Attested somewhere, some sense (loose) | 148 (85%) | 146 (83%) |
| Coded "Old World only" | 60 | 57 |

The headline does not move.[[ref:data/lab/setting/anachronisms/second_reading.json]] The second reader is a little more willing to call something
attested in the Americas at another time, and a little less willing to call it "Old World only".
The loose rule's generosity is not one reader's habit: both pass two thirds of the items Roper
does not confirm.

**The same question for North America.** The strict rule above asks about Mesoamerica. Readers
who place the book in North America propose two other settings. The same 227 questions were asked
again, with only the setting and the scale changed. Eastern North America uses the wording of the
next anachronism test (BOM-137): the Mississippi and Ohio valleys and the Great Lakes region, about
600 BC to AD 421. The Great Lakes setting is the lands around the five lakes with western New York,
same period. Each setting first had to code 12 things of its own whose answer is not in dispute:
native copper and burial mounds in the region in period; cacao and llamas in the Americas but not
there; wheat and war chariots in the Old World only; gunpowder nowhere. Both got 12 of 12.[[ref:data/lab/setting/anachronisms/other_settings.json]]

| Roper's items | Mesoamerica (strict) | Eastern North America (strict) | Great Lakes (strict) | Loose, the three readings |
| --- | --- | --- | --- | --- |
| The 175 he calls confirmed | 54 (31%) | 35 (20%) | 23 (13%) | 148 / 151 / 148 |
| The 31 he calls partly confirmed | 2 | 3 | 2 | 19 / 18 / 21 |
| The 21 he calls not confirmed | 0 | 0 | 0 | 14 / 17 / 16 |

The strict share falls as the setting narrows.[[ref:data/lab/setting/anachronisms/other_settings.json]] What passes in eastern North America is copper,
fortifications, breastplates, bows, spears and shields, corn and barley, pearls, salt, tents and
highways. What Mesoamerica could answer for and eastern North America cannot: writing, inscribed
stone monuments, kings, palaces, temples, large cities, cement, armies and wars of conquest. Most
of the rest is coded "Old World only" (66 and 72 of the 175).[[ref:data/lab/setting/anachronisms/other_settings.json]]

The controls give the scale. Spalding's manuscript and *Behemoth* both claim this region, and
their own things were already coded against it. On the book's 144 countable items:

| Text, strict rule for its claimed region | Strict | Loose |
| --- | --- | --- |
| Book of Mormon, eastern North America | 25 of 144 (17%) | 116 of 144 (81%) |
| Book of Mormon, the Great Lakes | 13 of 144 (9%) | 116 of 144 (81%) |
| Spalding's manuscript, its own region | 11 of 37 (30%) | 29 of 37 (78%) |
| Mathews, *Behemoth*, its own region | 23 of 57 (40%) | 52 of 57 (91%) |

Under the loose rule all are the same by Fisher's test. Under the strict rule *Behemoth* is higher
than the book in both settings, and Spalding is higher for the Great Lakes (for eastern North
America the gap, 30 against 17 percent, is within chance).[[ref:data/lab/setting/anachronisms/other_settings.json]]

**What it means, and what it doesn't.** Roper's list is real, and his trend is real in this reading
too: the later criticisms are the ones most often met. But "confirmed" in his sense is mostly the
loose kind, a thing attested somewhere or in some sense of the word. Only about a third of his
confirmed items are attested in Mesoamerica in the book's period, and a second model reading blind
finds the same. The loose kind comes just as easily to books of the 1800s set in antiquity:
Spalding's story gets it as often as the Book of Mormon does. So a high rate of loose confirmation
does not tell an ancient record from a modern one. It cuts both ways. By the same reading, the Book
of Mormon has no more out-of-place things than the controls, and 54 of Roper's items do meet the
strict test.

For a reader who places the book in North America, the strict test does not help. Fewer of Roper's
items are attested there in period than in Mesoamerica, and two novels of the 1800s set in that
region do as well or better on their own things. On a loose view of the translation, many of these
words can stand for something else, and the loose column is the fair one; there the book, the
controls and every setting look alike. What this removes is the tally as evidence either way.
All the codes are models' readings, two models for Mesoamerica, one for each North American setting.

### Where the three worlds disagree (BOM-109)

**The claim.** This test pulls together several claims that each look at one world. Bruce and
Brian Dale, and John Sorenson, count the book's matches with ancient Mesoamerica. Matthew Roper
counts confirmations of things once called out of place. Dan Vogel (*Indian Origins and the Book
of Mormon*, 1986) argued the other way: that the book's picture of ancient America is the one
Americans of the 1820s already had in print, with its mounds and forts, its fallen civilised
race, and its Indians descended from Hebrews.

**The logic.** A match that all three worlds share tells nothing. Kings, cities, wars and temples
belong to the Bible's Near East, to ancient Mexico and to the 1820s picture alike, so a list built
from such matches will "confirm" any of them. The features that can decide are the ones where the
worlds disagree: horses, coins, iron, maize, pyramids, counting in tens. So the test takes only
those features and asks which world each text sides with: the Bible's Near East; ancient Mexico, as
its own texts and the Spanish chroniclers describe it; or ancient America as an American of the
1820s pictured it.

**What each reading expects.** On the Mesoamerican reading, the book should side with ancient
Mexico, perhaps with some Near Eastern features carried by a people who, by its own account, came
from Jerusalem. On the Heartland reading the book's world is ancient North America, which none of
the three profiles describes directly; the nearest is the 1820s picture, which was a picture of
North America, though an imagined one. On the nineteenth-century reading, the book should side with
the 1820s picture, as Vogel argued, or with the Bible, which its author would have known best.

So a clear lean toward Mexico would favour the Mesoamerican reading, and a clear lean toward the
1820s picture would favour Vogel, though a Heartland reader could claim it too. That is what the
test was built to show, if it could first place texts whose world is known.

**Their way first.** Each published list credits an item when the word or idea is in the book.
None asks whose it is. The Dales' and Roper's lists are rerun their own way in BOM-112 and BOM-113.
Vogel prints no list of motifs, so his way cannot be rerun as he did it. Forty-two of his ideas
were keyed from his chapters; that is a coding of his prose, not his list, and it is labelled so.

**Vogel's way, as near as it can be followed.** Vogel works as a historian. For each idea he shows
two things: it was in print in America before 1830, and the Book of Mormon has it. Both halves can
be checked. His endnotes cite 81 earlier works. The library holds 66 of them in an edition printed
by 1829. The other 15 are mostly single issues of newspapers and magazines, such as the Palmyra
Herald of 1822 and the Wayne Sentinel of 1825.

For each of the 42 ideas, marker words found passages in the 1830 text and in the works he names
for it. A model read up to 15 passages of the book and up to 20 of his sources, and answered one
question for each: does this passage state the idea? (Simulated judging: a model reads, not a
person.) One yes is enough to count an idea as found. With none, the idea is "not found among the
passages judged". That is not the same as absent, because the rest of the text was not read.

The result: 27 of the 42 ideas are both in the 1830 text and in print before 1830 in a work Vogel
names.[[ref:data/lab/setting/three_worlds2/replication_vogel.json]] The book side found 33; his
sources, 31. Of the 52 works asked about, 30 gave at least one yes. Spalding's manuscript, which
was not printed until 1885, is kept apart: it has the earthen forts, the picket walls and the Old
World animals.[[ref:data/lab/setting/three_worlds2/replication_vogel.json]]

| Vogel's idea (our wording) | In the 1830 text: yes of passages read | In print before 1830: earliest source with a yes (copy read) |
| --- | --- | --- |
| Engraved metal plates | 12 of 15 | Haywood, 1823 |
| The forefathers once had a sacred book, now lost | 3 of 15 | not found among the passages judged |
| Great buildings of stone | 8 of 15 | Humboldt, 1811 |
| A temple like Solomon's | 10 of 15 | Manasseh ben Israel, 1650 |
| The slain of a great battle heaped up and buried | 1 of 15 | *North American Review*, 1817 |
| Towns fortified with earthen banks | 11 of 15 | Harris, 1805 |
| Earthen walls topped with pickets | 11 of 15 | Harris, 1805 |
| One people built the works from the lakes to Peru | 0 of 15 | Sullivan, 1795 |
| The civilised people destroyed at last in the north | 2 of 14 | not found among the passages judged |
| Iron or steel | 10 of 15 | Atwater, 1820 |
| Breastplates of copper or brass | 2 of 15 | Harris, 1805 |
| The ancients cleared the forests | 0 of 15 | not found among the passages judged |
| Two lands joined by a narrow neck | 4 of 4 | Burke, 1757 |
| The first Americans descend from Adam | 0 of 15 | Clavigero, 1787 |
| The Flood covered America too | 1 of 3 | Clavigero, 1787 |
| Settlers came from the tower of Babel | 2 of 15 | S. Mather, 1773 |
| The natives descend from Israelites | 6 of 15 | Thorowgood, 1650 |
| Two separate migrations | no passage to judge | not found among the passages judged |
| A land where no man had dwelt | 1 of 1 | Ethan Smith, 1823 |
| The first settlers crossed the ocean by ship | 9 of 15 | Carver, 1781 |
| The civilised settlers landed in the south | 0 of 15 | not found among the passages judged |
| Horses, cattle and other Old World animals | 9 of 15 | not found among the passages judged |
| Elephants or mammoths | 2 of 2 | *Port Folio*, 1807 |
| The honey bee brought from the Old World | 4 of 5 | Jefferson, 1787 |
| A civilised people destroyed by a savage one | 0 of 15 | not found among the passages judged |
| The destroyers were kin who fell away | 1 of 15 | Ethan Smith, 1823 |
| The ancient civilised people were white | 1 of 15 | not found among the passages judged |
| Dark skin came about by a change | 5 of 15 | Penn, 1683 |
| An idle, wild, bloodthirsty people | 7 of 15 | C. Mather, 1820 |
| Human sacrifice | 4 of 15 | Clavigero, 1787 |
| The forefathers kept the law of Moses | 11 of 15 | Adair, 1775 |
| The forefathers had the Hebrew scriptures | 11 of 15 | Ethan Smith, 1823 |
| Traditions of the Creation and the Flood | 2 of 15 | Boudinot, 1816 |
| Their language was Hebrew, or like it | 1 of 15 | Penn, 1683 |
| Their writing was Egyptian, or like it | 4 of 11 | not found among the passages judged |
| The gospel preached in ancient America | 5 of 15 | Clavigero, 1787 |
| Belief in one God, a devil, an afterlife | 2 of 15 | not found among the passages judged |
| God known as three in one | no passage to judge | Ethan Smith, 1823 |
| A white, bearded teacher | 0 of 15 | Beaufoy, 1828 |
| The 'other sheep' of John 10 | 7 of 12 | Sewall, 1697 |
| A New Jerusalem to be built in America | 8 of 8 | Sewall, 1697 |
| God takes the land and gives it to others | 0 of 15 | not found among the passages judged |

Most of the ideas were old by 1830. Thorowgood and Manasseh ben Israel printed the Israelite origin
and the temple like Solomon's in 1650. Adair has the law of Moses in 1775. Ethan Smith's *View of
the Hebrews* (1823) is the earliest yes for four: a land where no man had dwelt, the destroyers as
fallen kin, the Hebrew scriptures, and God as three in one. The misses on the book's side are mostly misses of the
passages, not of the book. "A civilised people destroyed by a savage one" is the Nephites' end, but
none of the 15 passages the markers drew states it, and two ideas had no marker in the book at
all.[[ref:data/lab/setting/three_worlds2/replication_vogel.json]]

What this shows is what Vogel claimed and no more. The ideas were in print, and the book has them.
It does not show that the book took them from there, and Vogel himself avoids saying that it did.
On the nineteenth-century reading this is the expected pattern. On the believing reading, a record
of a people from Jerusalem would also carry Israelite law, scripture and origin, and Americans who
read the Bible wrote about the same things. Both readings expect most of these overlaps. The test
that could separate them is the one this section set out to run: which world each feature sides
with.

**First design: counting words.** I built 56 features that can be counted, with each world's value
measured from its own books, and kept the 31 on which the worlds disagree and their books agree.
One correction was made after the source books were measured: Clavigero, comparing Mexican animals
with European ones, says plainly that horses and wheat came from Europe in the 1500s, so those
mentions were coded as absent from ancient Mexico.

**The check.** Eight texts whose world is known, none used to build the worlds, had to side with
their own world. All eight.

| Text | Sides with | Agreements (Near East / Mexico / 1820s) |
| --- | --- | --- |
| 1 and 2 Kings | Near East | 29 / 11 / 9 |
| Josephus, *Antiquities* | Near East | 24 / 8 / 10 |
| Josephus, *War* | Near East | 25 / 11 / 12 |
| Annals of the Cakchiquels | Mexico | 14 / 23 / 11 |
| Bernal Díaz, the conquest of Mexico | **1820s** | 12 / 15 / 24 |
| Spalding's manuscript | 1820s | 10 / 12 / 22 |
| *View of the Hebrews* | 1820s | 11 / 9 / 21 |
| Mathews, *Behemoth* | 1820s | 15 / 11 / 18 |

Seven of eight, so the Book of Mormon was not scored. Bernal Díaz was a Spanish soldier writing
about Mexico, and his book is full of his own side's things: guns, coins, horses. On a word count he
looks like the 1820s picture, which mixes Old World and New World things the same way. A
Mesoamerican text and a text about Mesoamerica are not the same thing. There was a setting under
which all eight pass (read "absent" only from texts over 50,000 words), but Díaz then passes by a
single feature. An instrument that flips on one setting is not ready to be pointed at the
question, so it was not adopted.

**Second design: whose is it?** The word count gave a horse to whoever's book it was in, and in
Díaz most horses are the Spaniards'. A rule based on nearby words could not tell them apart: of 87
firearm mentions in Díaz, 30 could not be placed either way. So a model reads each mention and says
whose it is (the book's own people, outsiders, the author's own world, a figure of speech, a
prophecy) and what the passage says (they have it, lack it, it was brought). The features were
rebuilt, 45 of them, each from a published source: the Dales, Roper, Coe, Vogel, and a world
ethnographic database. Before any real reading, the model had to pass 150 made-up passages with
known answers, and two readings of the same real mentions had to agree.

It missed, in two ways. On "whose", the made-up passages were perfect, 150 of 150. On "what" it
got 109 of 150, under the bar of 85 percent; every miss was a passage where the answer key itself
was arguable, and where the score actually uses the answer it was 60 of 60. The other miss was
real. Two readings of the same 98 real mentions agreed on whose only 76 percent of the time (bar
80). Most of the disagreement fell between "the people the book is about" and "the author's own
world", largely in *View of the Hebrews*, an essay where the author talks about the Indians in his
own voice. That line is the one the test turns on.

**Third design: aimed at the two misses.** The reader is graded the way the score uses it (is this
the book's own people, yes or no), with a key that accepts every fair answer. A written rule with
worked examples draws the line between the book's own people and the author's own world, tested on
130 new made-up passages aimed at that line. The real mentions are read by two different models,
not one model twice. And two Mesoamerican sources were added: Paul Kirchhoff's 1943 list of the
traits that define Mesoamerica, which maps onto 18 of the features and adds the ball game and
raised-field farming; and Ralph Roys's 1933 translation of the Chilam Balam of Chumayel.

The reader's check passed. On the 130 made-up passages it said whose correctly every time and got
"what" and "where" right on all 80 that have an answer. On 100 real mentions read by two models,
they agreed on whose 89 times in 100 (kappa 0.77, against bars of 80 percent and 0.6). Where both
said the book's own people, they agreed on what the thing was 53 times in 54. So the long reading
went ahead, about 16,000 questions (simulated judging), with every answer made readable before
scoring.

**The check, with every answer in: missed.** A text passes if its own world leads the next one by at
least two agreements and stays alone in the lead in at least 90 percent of 2,000 resamples of the
features.

| Known text | Its world | Sides with | Lead | Alone in the lead | Pass |
| --- | --- | --- | --- | --- | --- |
| 1 and 2 Kings | Near East | Near East | 6 | 99.9% | yes |
| Josephus, *War* | Near East | Near East | 5 | 99.9% | yes |
| *View of the Hebrews* | 1820s | 1820s | 3 | 97% | yes |
| Gage, *The English-American* (1648) | Mexico, seen by an outsider: needs only to beat the 1820s | his own day (Mexico 7, 1820s 5) | 2 | | yes |
| Spalding's manuscript | 1820s | 1820s | 4 | 82% | no |
| Bernal Díaz | Mexico | Mexico | 3 | 75% | **no** |
| Mathews, *Behemoth* | 1820s | 1820s | 1 | 32% | no |
| Annals of the Cakchiquels | Mexico | Mexico | 1 | 69% | no |

<!-- fig:bom109_known -->

Every one of the eight leans the right way, but four lean too lightly to count, and Díaz, which had
to pass, is one of them. While the reading was still filling in, Díaz passed; with every answer in,
he missed. His lead was never large. So the Book of Mormon was not scored, in the third design as
in the first two.

**Why it missed.** A feature stays in the comparison only if the worlds disagree on it and each
world's own books settle it. Twenty survived: chariots, camels and asses, cattle, sheep, swine,
vine and olive, iron, silk and linen, the plough, tents, maize, cacao, maguey, feathers, turkeys,
dogs eaten, pyramids, causeways, canoes, printing. The famous ones fell out as unsettled: horses,
wheat, coins, brass, metal plates, mounds, forts, a vanished race, Hebrew descent, Hebrew language,
Egyptian script. Unsettled means that each world's own books, read for whose the thing is, do not
agree among themselves often enough to give a value. The features the debate is about are the ones
the sources themselves are split on. What is left is mostly farming and animals, and a short text
that mentions few of them (the Cakchiquel annals state three) cannot lead by much.

**A fourth design.** Every wrong call behind the four misses was examined. Half
were "absent" read from silence: Díaz never matches "turkeys" or "pyramids" in 239,000 words,
because he writes "fowls" and "temples". Others were native animals under Old World names: Díaz's
"hogs of the country, with the navel on the back" are peccaries, and the "cattle" of Cíbola are
bison. And the Mexico world had too few books, so horses, coins and metal plates dropped out for
everyone. A fourth design addressed all of that, with eight more Mexico sources (Clavigero's second
volume, Prescott, Bancroft, Joyce, three codex translations), period words, a question about native
kinds, and silence counted only in non-fiction.

Before any new reading, the old answers were scored under the new rules. The best mix passed 5 of
8. And counting silence only in non-fiction had a cost: Spalding and *Behemoth* then state only
three or four features each, too few for any lead, and the Cakchiquel annals fail under every rule
for the same reason. Two of the three 1820s known texts could never pass, however good the method,
and dropping them would leave the world the debate is about barely tested. Each fix was
reasonable, but four designs bending toward a check risk fitting the method to the check rather
than to the question. So the fair trial of the fourth design is not those eight texts. It is texts
of known world that played no part in building it.

**The fourth design, run, and tried on new texts.** I ran it as built: about 3,200 new questions,
simulated judging by an AI model (Sonnet), every answer readable before scoring. Its new question,
whether a passage marks a thing as a native kind or as something brought by outsiders, passed its
own check first. It got all 40 made-up passages right, and on 60 real mentions Sonnet and Opus
agreed 93 times in 100 (kappa 0.78).[[ref:data/lab/setting/three_worlds4/d2_check.json]]

On the eight known texts it did what the structural step foresaw: 4 of 8. The two Near East texts
and *View of the Hebrews* pass, and Gage beats the 1820s picture. Díaz sides with Mexico by 5 but
stays alone in the lead in only 88 percent of resamples, under the 90 percent bar. The Cakchiquel
annals state 4 kept features, Spalding 7 and *Behemoth* 4, too few for any lead. So the Book of
Mormon was not scored.[[ref:data/lab/setting/three_worlds4/check.json]]

The new trial uses the fifty texts that build the profiles: the Bible's books and Josephus, the
outsider books on the Bible lands, the Mexican sources new and old, and the 1820s antiquities,
origin books and stories. None was ever a known text. Each was taken out of its own world's
profile in turn, the profile rebuilt without it, and the text scored by exactly the known-text
rule. Set in advance: the rules work on new texts if at least three quarters pass in each world,
and none passes for a world not its own.[[ref:data/lab/setting/three_worlds4/held_out.json]]

| World | Texts | Own world ahead | Pass (lead of 2, 90%) | State fewer than 3 features | Pass for a wrong world |
| --- | --- | --- | --- | --- | --- |
| Near East (Bible world) | 13 | 12 | 9 (69%) | 1 | 0 |
| Mesoamerica | 15 | 12 | 8 (53%) | 2 | 0 |
| 1820s picture | 22 | 9 | 2 (9%) | 7 | 1 |

<!-- fig:bom109_heldout -->

**Missed.** No world reaches three quarters, and one text passes for the wrong world.[[ref:data/lab/setting/three_worlds4/held_out.json]]
The misses have a shape, and it is the same one the eight known texts showed.

- **Long books about a world place well.** Every long outsider book on Mexico passes (Bancroft,
  Clavigero, Humboldt, Joyce, Prescott, Robertson, Spinden), and so does the *Popol Vuh*. Of the
  nine parts of the King James Bible, seven pass, and so does Josephus's *Antiquities*; the
  Prophets lead by 4 but in only 87 percent of resamples. The two outsider books on the Bible lands
  that miss (Harmer and Calmet) lead by 3 and 4, alone in the lead in 80 and 85 percent.
- **Short texts cannot.** The short native Mexican texts (the Maya chronicles, the Nahuatl songs,
  Roys's *Chumayel*, the Codex Mendoza, Phillips) state between one and eight of the kept
  features, and the Epistles two. Seven of the 1820s texts state fewer than three, three of them
  none at all.
- **The 1820s picture is not its own world.** Of the 1820s books long enough to state 15 features
  or more, only Adair and Boudinot pass. The rest lean the right way by too little, or lean to
  Mexico: McCulloh's *Researches* of 1817 passes for Mesoamerica, and his 1829 book and del Río's
  report on Palenque side with it. Side by side, the agreements show why. Adair agrees with the
  1820s profile on 20 features and with Mesoamerica on 15; McCulloh 1829 with Mesoamerica on 21 and
  the 1820s on 17. The writers of the 1820s built their picture of ancient America largely out of
  the Mexican sources, so the two profiles overlap, and an 1820s book about ruins reads as
  Mesoamerican.

So the fourth design places the Bible's world and Mexico about as well as the length of the text
allows, and it cannot tell the 1820s picture from Mesoamerica. That second failure matters most,
because the question about the Book of Mormon is exactly whether its picture is Mesoamerica's or
the 1820s'. A method that cannot separate those two for books whose answer is known cannot
separate them for the book.

**One row reported apart.** One more group was read the same way: 32 works of 1780 to 1829 about the
Native Americans of the writers' own day, kept out of the 1820s profile from the start because they
describe real people, not an imagined past. It states 19 of the 20 kept features and sides with the
1820s picture: agreements Near East 8, Mexico 11, 1820s 16, a lead of 5, alone in the lead in 95
percent of resamples. Its picture is the frontier's: cattle, iron, tents, maize, canoes, feathers
and dogs eaten present; chariots, camels, vines, silk, pyramids and causeways absent. Since the
check missed, this is reported, not scored, and it is no surprise: 1820s books, judged against a
profile drawn from other 1820s books. One of the 32 works is left out, its last answer unreadable.

**What it means, and what it doesn't.** This test cannot say which world the book's picture belongs
to, for the Mesoamerican, Heartland or nineteenth-century reading. That is not because the book is
unclear; the method cannot reliably place texts whose world is already known, and on fifty texts
it had never been checked on, it cannot tell the 1820s picture of ancient America from
Mesoamerica, because that picture was largely drawn from Mexican sources. Two findings stand,
and both bear on every side's lists. Every published list counts a word as a thing its people had,
without asking whose it is, and Díaz shows how wrong that can go. And each world's own books
disagree among themselves on horses, coins and metal plates, the very features the argument is
about, so a confident answer on those features from any list is ahead of its sources.[[ref:data/lab/setting/three_worlds3/result.json]]

**Next.** The narrower question, whether the book contains things that cannot belong to the
ancient Americas, is taken up by the anachronism tests: BOM-113 reads the published lists, and
BOM-134 reads genuine ancient texts the same way as the book, to see how many such slips a real
ancient text carries.

### Words that were supposed to be dead (BOM-118)

**The claim.** Royal Skousen and Stanford Carmack list words and phrases in the Book of Mormon used
in senses that, by the Oxford English Dictionary's dated citations, had dropped out of English long
before 1829. "Arrive to" a place, for arrive at. "It was desirous" for it was desirable.
"Depressed" for made weaker. "Hurl away" for drag away. Skousen's 2018 summary article in *BYU
Studies Quarterly* puts the list at 64 items, 39 words and 25 phrases, which he says disappeared from
English before the mid-1700s and are not in the King James Bible.

**Why it would matter.** If these senses really had died out a century or more before 1829, Joseph
Smith could not have learned them from the people around him, from the books of his day, or from the
Bible. That is
the inference Skousen and Carmack draw: the vocabulary, like the book's grammar, points to an English
that was not his own, and so to a text given to him rather than composed by him.

The weak point is the dictionary. Its dates come from the quotations its volunteer readers happened
to collect, and the last quotation for a sense is not the last time anyone used it. So the test is
simple to state. Search a large library of books printed between 1740 and 1830 for each sense.

**What each reading expects.** For readers who take the book as an ancient record translated by the
gift of God, on the "tight" view that Skousen and Carmack hold, the English was given word for word
and could include senses no one used any more. That view expects at least some of the list to be
truly absent from the period. On the "loose" view, Joseph Smith put the meaning into his own words,
so his vocabulary should be the vocabulary of his time, and the items should turn up in it.

For readers who take the book as written in the 1820s, the author used the words he knew. That
reading expects the items to be found in the period's writing, or at least in the kinds of books an
author in Bible style would read.

What the test can say: how many of the items were still in use in print between 1740 and 1830.
What it cannot say: anything about the spoken English of rural New York, which was never printed.
Finding a sense in print shows it was available. Not finding it in print is weaker, because the
search can miss.

**Their way first.** Their evidence is the dictionary's dated citations plus their own searches. The
full list with every date is in Skousen's book *The Nature of the Original Language of the Book of
Mormon*. This test used the open 2018 article, which gives 48 of the 64 items, each with its claimed
sense and the verse it cites. The dated citations themselves were not re-checked.

What could be checked their way was the verses. Four items rest on Skousen's reconstruction of the
original text, not on what the 1830 edition prints. Where he reads "sermon", "depart", "great" and
"raigned", the 1830 printing has "ceremony", "parted", "the governor" and "arraigned". Those four are
not in the text as printed, so they were set aside. Two more, "about to" and "but if", have old and
ordinary senses that share every construction, so no search can pull them apart. That leaves 42.

**The method.** For each item, search the books of 1740 to 1830 and have a model read each passage
found and say whether it carries the claimed old sense or the ordinary one. This is simulated
judging, a model reading, not a person.

**The pilot, and what it changed.** Ten items went first, on a sample of 300 books a decade. Before
reading any library passage, the model had to read each item's own verse in the claimed sense; the
bar was 8 of 10. With a small model and 60 words of context, it read 7. With a stronger model and
the whole paragraph, it read 8, and that set-up was kept for the full run. The pilot taught a bigger
lesson too. Five random hits a decade never once showed the old sense for five of the ten items. A
rare sense does not turn up by chance, so a full run had to aim at it.

So each search was cut down to the construction of the cited verse: "arrived to" followed by a
place, not every "to". The patterns were tested on the pilot's sample, the ten that found nothing
were widened, and the one that found far too much was narrowed. Then all 207,082 books printed 1740
to 1830 in the library were scanned, along with Bible-style books and Joseph Smith's other texts,
and the model read up to 60 passages per item per decade: 8,444 library passages in all.

**The check.** Per item, before any library passage counted: the model had to read the Book of
Mormon's own verse in the claimed sense, and ordinary uses of the word as ordinary. 34 of the 42
items passed. Eight did not, "break" and "mar" among them; the model could not see the claimed sense
even in the book's own verse, so its reading of the library could not be trusted for them, and they
are counted as not tested.

**Checking the answers.** The model said "claimed sense" 2,509 times. Each of those was put to a
second, stronger model with a three-way question: the writer's own words, a quotation or reprint of
something older, or not the sense after all. Then the passages were read by the AI assistant: every
one behind an item resting on ten books or fewer, and four at random from each of 15 larger items.
That is three readings, all by AI, none by a person.

The last reading mattered. Three finds for "to that" meaning "until" were the old long s: the
scanner had read "so that" as "to that". Seven finds for "molten" as a verb were one speech by the
Irish lawyer John Philpot Curran, printed in seven editions, and it is the ordinary participle
anyway. Every find for "give" meaning describe was someone who "gave the land the name of"
something. Three of five "into a effect" were smudged "into effect". That reading changed 71
verdicts. In the random sample of 60 from the larger items, the second model had been right on 52.

It also led to one rule: a passage reprinted in several books counts once. An item counts as "still
in use" only with two separate passages in a writer's own words, not two printings of one.

**The result.**[[ref:data/lab/reruns/archaic_vocabulary/full.json]][[ref:data/lab/reruns/archaic_vocabulary/pilot.json]]

<!-- fig:bom118_items -->

| Outcome | Items | Which |
| --- | --- | --- |
| Still in use 1740-1830, in the writer's own words, two or more separate passages | 21 | arrive to (316 passages), flatter into (120), on the Nth month (73), strong hold (55), do away (52), in the favor of (34), devour (24), extinct (23), be aware (18), hail (18), depressed (17), course (11), belief on (10), in the Nth day (10), desirous (7), for the cause of (5), begin to (3), call (3), hurl away (3), belove (2), into an effect (2) |
| Found once | 2 | counsel (1813), cross (1789) |
| Not found | 11 | molten as a verb, consigned, give, rebellion, rent, views, welfare, whereby, somewhat contentions, to that, where unto |
| Not tested | 14 | 6 with no workable search, 8 where the model missed the item's check |

Some of the 21 are everywhere. People "arrived to" an age or a height all through the period. A
senator in 1827 said "it was desirous they should be performed". Basil Hall, travelling in 1827
and 1828, saw houses in Rochester, New York, built on wheels "for the avowed purpose of being hurled
away when the land should be sold". All but one of the 21 are found as late as the 1820s; the
exception, "call", is last found in the 1790s.

The Bible-style books and Joseph Smith's other texts were thin ground: only 10 items had any hits in
them. "In the fourth day" turns up 22 times in the Bible-style books, almost all quoting scripture.
By the two models' reading, Joseph Smith's own other texts use "be aware" in the claimed sense six
times.

**A blind second reading.** Every reading above was done by AI models, and the second model was
told what the first had said. So the passages were read once more, by the stronger model, with no
word of any earlier verdict: every passage the first model had marked for the eleven thin items (up
to 60 an item, 286 in all), and ten from each of the twelve larger items. It sorted each into the
writer's own words, a quotation or reprint, or not the sense. This is simulated judging again, a
model and not a person.[[ref:data/lab/reruns/archaic_vocabulary/whats_left.json]]

It agreed with the full run's final verdicts on 367 of the 406 passages (90 percent; kappa 0.85).
Counting only passages that both readings call the writer's own words, eight of the nine thin items
that persisted still persist:[[ref:data/lab/reruns/archaic_vocabulary/whats_left.json]]

| Item | Separate passages, full run | Separate passages, both readings | Verdict, both readings |
| --- | --- | --- | --- |
| belief on | 10 | 9 | still in use |
| in the Nth day | 10 | 10 | still in use |
| desirous | 7 | 7 | still in use |
| for the cause of | 5 | 5 | still in use |
| begin to | 3 | 2 | still in use |
| hurl away | 3 | 2 | still in use |
| belove | 2 | 2 | still in use |
| into an effect | 2 | 2 | still in use |
| call | 3 | 1 | found once |
| counsel | 1 | 1 | found once |
| cross | 1 | 0 | not found |

"Call", as a need, drops from three passages to one, and "cross", as contradict, loses its single
find. The larger items hold: of the ten sampled from each, the blind reading confirmed most of the
own-words passages, from 10 of 10 ("depressed", "in the favor of") down to 3 of 6 ("devour").

**Wider searches for the eleven not found.** Each of the eleven had been searched by one narrow
construction, the one in its cited verse. So each got a wider one, still built on that verse, and
checked first against the verse itself: "consigned to" any verb of fate, not only "consigned that";
"views" of or in a vision, and "glorious" or "prophetic views"; "welfare" of an expedition or an
undertaking. All 207,082 books were scanned again, and up to 60 new passages per item per decade were
read: 2,864 in all. The first model marked the claimed sense 219 times. Each of those went blind to
the stronger model, and then the assistant read every passage both models had kept.[[ref:data/lab/reruns/archaic_vocabulary/whats_left.json]]

| Item | New passages read | Kept by both models | Separate passages after the assistant's reading | Verdict |
| --- | --- | --- | --- | --- |
| views (visions) | 315 | 23 | 16 | still in use |
| consigned | 125 | 25 | 13 | still in use |
| welfare (success of an undertaking) | 224 | 13 | 10 | still in use |
| rebellion (against an enemy) | 39 | 2 | 1 | found once |
| molten as a verb | 232 | 26 | 0 | not found |
| give (describe) | 177 | 5 | 0 | not found |
| to that (until) | 484 | 1 | 0 | not found |
| rent (the torn piece) | 154 | 0 | 0 | not found |
| somewhat contentions | 326 | 0 | 0 | not found |
| whereby (why) | 357 | 0 | 0 | not found |
| where unto | 431 | 0 | 0 | not found |

The finds read plainly. A dying man in the 1820s: "I have had such manifestations and such glorious
views as with a mortal tongue I can never describe." A missionary in Africa thanks a governor "for
his good-will and regard for the welfare of our undertaking." An essayist of the 1780s asks whether
men are "consigned to live by the labour of their hands." The last carries a caution: the book's
construction is "I am consigned that", and the finds are "consigned to" with a verb. The sense, a lot
that has fallen to someone, is the same; the build is not.

The reading also took away finds. All 26 for "molten" were the old participle of "melt" ("the smith
has molten a god of gold", fat "molten down"), not "molten" used as a verb in its own right, as in
"did molten out of the rock". The five for "give" were one passage from Cook's voyages, in which a
mapmaker gives a coast "a very southern trend". The one for "to that" was a scanned "so that".

**New checks for the eight the model missed.** These eight had failed their check: the first model
could not see the claimed sense in the book's own verse. Asked of the stronger model, with the same
questions, six passed. "Mar" and "search knowledge" failed again, so no model reading here can test
them. For the six, up to 30 passages per decade were read by the stronger model, 839 in all, and every
"claimed sense" was read blind by the first model, then by the assistant.[[ref:data/lab/reruns/archaic_vocabulary/whats_left.json]]

| Item | Passages read | Kept by both models | Separate passages after the assistant's reading | Verdict |
| --- | --- | --- | --- | --- |
| opinion (a considered judgment) | 214 | 114 | 110 | still in use |
| reserve (preserve) | 138 | 56 | 22 | still in use |
| tell (foretell) | 117 | 6 | 5 | still in use |
| break (hinder) | 169 | 0 | 0 | not found |
| but (unless) | 107 | 0 | 0 | not found |
| idleness (idle talk) | 94 | 0 | 0 | not found |

"Give it as my opinion" is everywhere: physicians, judges, boards of officers. In the Andre affair of 1780 a
board of general officers "have given it as their opinion, that Major Andre comes under the description of a
spy". "Tell things to come", for foretell, turns up five times. "Reserve" needs care. Of the 56
passages the two models kept, 30 had a scanning fragment just before the word, "j> reserve" or
"pr reserve": the scanner had lost the p of "preserve". Those were struck. The 22 left read cleanly,
"prayed to God to reserve me safe in my designed voyage", but some may hide the same fault. One
"break" passage could not be read at all: asked twelve times, the model answered in prose each time,
so it is left out, not counted.

**The list as it now stands.** With the blind reading and the two follow-ups, the 48 items of the
2018 article come out like this:[[ref:data/lab/reruns/archaic_vocabulary/whats_left.json]]

| Outcome | Items | Which |
| --- | --- | --- |
| Still in use 1740-1830, two or more separate passages | 26 | the 20 above that held under the blind reading, and views, consigned, welfare, opinion, reserve, tell |
| Found once | 3 | counsel, call, rebellion |
| Not found | 11 | molten as a verb, give, to that, rent, somewhat contentions, whereby, where unto, break, but, idleness, cross |
| Not tested | 8 | 6 with no workable search; mar and search knowledge, which neither model could read in the book's own verse |

**What it means, and what it doesn't.** Of the 40 items that could be tested, 26 were still in
written use between 1740 and 1830, in the writers' own words, and three more turn up once. The
dictionary's last citation is not the last use. For the argument, that means the list as a whole
does not show a vocabulary out of reach in 1829. On the tight view, the claim was never that every
item must be unknown to Joseph Smith, only that the English was given; this result removes most of
the list as evidence for that, without touching the view itself. On the loose view and on the 1820s
reading, these items are what they expected: words of the period.

Eleven items were not found, and that is real. It is also limited. "Not found" means not found by one
or two constructions, read up to 60 passages a decade, in printed books. Seven of the eleven were
searched twice, the second time more widely, and still not found. Those eleven are the part of the
list still standing, and they are what either reading would have to account for: on the tight view
as words given from an older English, on the 1820s reading as uses that print did not record or the
search did not catch.

Several limits apply to the 26 as well. Four rest on two passages (belove, into an effect, begin to,
hurl away), and for some the sense is a judgment call. "Consigned" is found in a different build
from the book's, and "reserve" may still hold some scanned "preserve". No person has checked any of
it: three model readings and the assistant's. The full lists of passages are kept for anyone who
wants to read them. Eight items could not be tested, and the 16 items of the full list not in the
2018 article are not tested here.

### Hebrew and Egyptian in the Uto-Aztecan languages (BOM-117)

**The claim.** Brian Stubbs, a linguist, spent decades on the Uto-Aztecan family: Hopi, Yaqui,
Nahuatl and about thirty more. In 2015 he published about 1,500 sets pairing their words with Hebrew,
Aramaic and Egyptian words, under a table of sound rules: this Hebrew sound becomes that Uto-Aztecan
sound. He reads it as a large layer of borrowed words from contact, not a shared ancestor. People
cite it beside the Book of Mormon. Critics, Chris Rogers and Magnus Pharao Hansen among them, said
the comparative method was not properly applied and that matches this loose turn up by chance.
Nobody, as far as I could find, had asked the question every linguist asks first: how many matches
like these turn up between languages that never met?

**Their way first.** Stubbs wrote three books that matter here, and I have all three.

The first is his life's work on the family itself: *Uto-Aztecan: A Comparative Vocabulary*. The
edition I graded is the revised online edition from 2020, so that is the one I am describing. It has nothing about Hebrew or Egypt in it. It is the ordinary linguist's job: about
2,700 numbered sets, each one a reconstructed ancestor word (Proto-Uto-Aztecan) with the words in
the daughter languages that come from it, and a table of which sound in the ancestor becomes which
sound in Hopi, Yaqui, Nahuatl and the rest. He is careful in it. He says a set found in only one
branch of the family "can hardly be considered" an ancestor word until another branch turns up
(p. 1). He marks his own doubt in numbers: probable is 60-99%, possible 20-60%, less likely under
20% (p. 2). And he lists the ancestor's consonants he thinks are mostly secure: thirteen of them
(p. 12).

The second is the 2015 book, which is posted free for private reading. That is where the roughly
1,500 Hebrew, Aramaic and Egyptian sets are, with their own table of sound rules: this Hebrew sound
becomes that Uto-Aztecan sound. The 2015 sets point back to the vocabulary by number. 1,068 of the
1,522 sets I found cite at least one vocabulary set, 1,126 different ones in all. So the vocabulary
is the ground the Near Eastern claims stand on, and I could check the claims against it.

The third is his newest: *Changes in Languages from Nephi to Now*, a shorter book for general
readers, in a third edition from 2025. It carries his sound table again, as its Appendix F, and
about 290 numbered examples, each pointing back to a set in the big book by number.

I did it his way, in three steps.

First, the 2015 book alone. I drew 150 of his sets at random and had a program read them against
his 2015 table. 71 were laid out clearly enough for a program to read. Of those, 41 follow his
table at every consonant, and 62 at the first one. Then a harder question, still on his terms: for
the same Uto-Aztecan word, how many *other* Hebrew or Coptic dictionary words would pass the same
rules? On sound alone, a median of 44. Once the meaning has to be at least as close as his, a
median of 1, and for 34 of the 71 there was no other candidate as good. So his meanings do real
work. The sound rules alone are loose.[[ref:data/lab/setting/uto_aztecan/his_way.json]]

That left 79 of the 150 that the program couldn't read: no tags, no index line it could parse, or
no way to tell which of his strands a set belonged to. So a model read those 79 for me (a simulated
reading, not a person's). For each set it pulled out the Near Eastern word, the Uto-Aztecan word,
their meanings and the strand, and I ran the same rule check on what it pulled out. It could place
42 of them. For 36 it said the strand was unclear, and one had a sound that isn't in his table. The
42 follow his table less often than the clean ones did: 12 at every consonant, 30 at the first.
Put together, that's 113 sets read: 53 follow his own table all the way through, and 92 at the
first consonant. So a little under half of his sets keep his own rules from start to finish. If I
take the 36 "unclear" ones and let each use whichever of his two Semitic columns suits it best,
which is as generous to him as I can be, 18 of them pass. I also had the model rate how close his
meanings are for the 71 clean sets. It called 37 the same meaning, 33 related, and just one
distant. That's closer than my program's rough word-matching thought: the model put 20 pairs closer
than the program had, and only 10 further apart. Hold the other dictionary words to that closer bar
and the median number of rivals drops from 1 to 0. For 47 of the 71 there is no rival at all, and
only 6 have ten or more. So on meaning, his pairs hold up better than my program gave them credit
for. Two cautions. This is a model's reading. In one set it called a Hebrew word Egyptian, so a
slip like that changes which column gets checked. And my program doesn't match "flies" to "fly",
so some of its "no link" sets are really closer than it says.[[ref:data/lab/setting/uto_aztecan/his_way_judged.json]]

Then a second model, opus, read the same 79 sets blind, with the same question word for word. Like
the first, that's a model's reading, not a person's, and I set it up after seeing the first
model's answers. The two pulled out the same Near Eastern consonants in 78 of the 79 sets and the
same Uto-Aztecan consonants in 70. They gave the same strand in 73% (Cohen's kappa 0.60, where 0 is
chance and 1 is perfect). Almost every disagreement was one model naming a strand where the other
said "unclear": 20 of the 21. Only once did they name different strands. Where both readings could
be checked against his table (33 sets), they agreed 97% of the time on whether the set follows it
all the way. Opus could place one more set, and more of its sets passed: 19 at every consonant, 32
at the first, against 12 and 30. Added to the 71 clean ones, that comes to 60 of 114 following his
table all the way through, against 53 of 113. So "a little under half" becomes "about half", and
the reading is steady where both models commit. Two models from one family can share blind spots,
so this shows consistency, not correctness.[[ref:data/lab/setting/uto_aztecan/his_sets_agree.json]]

Second, the same sets against his own vocabulary. About one in five of the vocabulary sets that
the 2015 claims cite is found in only one branch of the family (19.4%, against 26.1% across the
whole vocabulary). By his own rule in the vocabulary, those are not yet ancestor words. His 2015
table also sends some Hebrew sounds to b, q and ŋ. None of those is among his own thirteen ancestor
consonants; in his vocabulary they turn up only in particular daughter languages. And when I swapped
in the vocabulary's own reconstruction for the form the 2015 book compares, fewer sets followed his
2015 table, not more: 25 of 56, against 30 of the same 56 with the 2015 forms. 38 of the 71 use the
vocabulary's headword form as it stands. The rest use a different form.[[ref:data/lab/setting/uto_aztecan/vocabulary.json]]

Third, the test his rules had never had. I took every ancestor word in the vocabulary that has a
meaning I could match to a standard word list. That came to 1,888 pairs. Then I asked how often his
2015 rules turn up a Hebrew word of the same meaning. And, the part nobody had done, how often the
same rules turn up a Finnish, Japanese, Tamil, Basque, Georgian, Hungarian, Korean or Quechua word
of the same meaning. These eight languages never met Uto-Aztecan. Each language was also compared
against itself with the meanings shuffled 10,000 times, because a language with lots of p's and
t's passes loose rules more often for no reason at all.

| List | Rules | Matches on the same meaning | With meanings shuffled | p |
| --- | --- | --- | --- | --- |
| Biblical Hebrew (Strong's) | his Semitic | 4.4% | 3.8% | 0.076 |
| Modern Hebrew (a standard word list) | his Semitic | 4.1% | 2.2% | 0.0002 |
| Arabic | his Semitic | 4.4% | 3.4% | 0.018 |
| Eight languages that never met Uto-Aztecan | his Semitic | 1.2% to 4.2% | | 0.064 to 0.85 |
| Coptic (late Egyptian) | his Egyptian | 1.7% | 1.5% | 0.25 |
| The same eight | his Egyptian | 0.2% to 2.3% | | 0.060 to 0.80 |

By the rule, the answer is that his rules find look-alikes in
languages that never met Uto-Aztecan about as often as in Hebrew. Biblical Hebrew came out 0.58
points above its shuffled self. The best of the eight controls came out 0.56 points above its own.
That is a tie. Coptic showed nothing. None of the eight controls reached the bar either.[[ref:data/lab/setting/uto_aztecan/vocabulary.json]]

But one thing did not come out flat. The Modern Hebrew list stands out: 1.9 points above its
shuffled self, more than three times the best control, at p = 0.0002. Arabic leans the same way.
Looked at closely, it cuts both ways. Several of the matches are loose. One Hebrew word for "like" passes against four
different Uto-Aztecan "like" sets. Most of the gap comes from Modern Hebrew's low shuffled rate,
not from a high match rate. And my copy of the vocabulary is the 2020 revision, made after the
2015 book, so some of its reconstructions may already lean toward the Semitic reading. It is a lead,
not a finding. All of this is by rule; nobody has read the sets by hand.

So I gave the lead one fair chance. I kept only the
ancestor words found in at least two branches of the family. That is his own standard for a real
ancestor word. And I used one pair per meaning, picking the Uto-Aztecan set found in the most
branches. That way four "like" sets could not all count. That left 578 meanings. Everything else
stayed the same: same rules, same lists, 10,000 shuffles. The lead would hold only if Modern Hebrew
beat every control *and* got under p = 0.01. It came close and missed. Modern Hebrew was still 2.0
points above its shuffled self, ahead of the best control (Hungarian, 1.3). But the p came out
0.0117, just over the line. Biblical Hebrew (p = 0.19), Arabic (0.055) and Coptic (0.26) showed
nothing either, and no control crossed the line. One more thing I checked, and planned to: are the Modern Hebrew matches even old words? By rule, 7 of the 16 have a Biblical Hebrew
word with the same consonants and meaning. The other 9 I could not find in the Biblical
dictionary. So even a pass would have rested partly on words from the wrong era. The lead does not
hold. I am not going to keep cutting the data until it does.[[ref:data/lab/setting/uto_aztecan/vocabulary_rerun.json]]

**His newest table and his own best examples.** First I set the 2025 table beside the 2015 one,
cell by cell, with the same program. All 79 cells are the same. So every result above that rests
on his table stands as it is, and nothing needed rerunning: the check of his sets, the vocabulary
test against the eight never-met languages, the planted Yaqui layer, the short-list check.[[ref:data/lab/setting/uto_aztecan/stubbs2025.json]]
He now counts 1,657 sets, in a 2023 second edition of the big book, and at least 430 of them
Egyptian.[[ref:data/lab/setting/uto_aztecan/stubbs2025.json]] My copy of the big book is the 2015
one, with 1,522 sets I could find. That doesn't matter for what follows: all 284 of the 2025
examples I could tie to a number point to a set that is already in the 2015 book.[[ref:data/lab/setting/uto_aztecan/stubbs2025.json]]

The 2025 examples are a different kind of sample. The 150 above were drawn at random. These 285
are the ones he chose to show readers, under headings like "Hebrew b becomes Uto-Aztecan p". If
the layer is real, his chosen examples should be at least as tight as his average set, probably
tighter. If the matches are mostly what loose rules and a big dictionary throw up, his best should
look much like his average. So I ran them through exactly the same check as the random 150.

| | Random 150 from the 2015 book | His 285 examples in the 2025 book |
| --- | --- | --- |
| Read by the program | 71 | 253 |
| Follow his table at every consonant | 41 (58%) | 135 (53%) |
| Follow it at the first consonant | 62 (87%) | 231 (91%) |
| With a lost last consonant allowed | 44 (62%) | 156 (62%) |
| Other dictionary words that pass on sound alone (median) | 44 | 46 |
| Other words that also have a meaning as close (median) | 1 | 0 |
| No other word as close | 34 of 71 | 150 of 253 |

His chosen examples follow his own table no more often than random sets do (53% against 58%;
Fisher's exact test, p = 0.59).[[ref:data/lab/setting/uto_aztecan/stubbs2025.json]] By strand:
57 of 109 Semitic-p, 56 of 102 Egyptian, 22 of 42 Semitic-kw. The misses I looked at are mostly of two kinds.
A t in the middle of a word stays t, often a doubled one, where the table sends a middle t to r or l.
Or a last consonant drops away, which for r he explains in his prose. Allow a lost last consonant and his examples come to 62%, the same as the
random ones.[[ref:data/lab/setting/uto_aztecan/stubbs2025.json]] On meaning, his examples do
well. For 150 of the 253 there is no other dictionary word that passes his rules with a meaning as close,
and 166 share a plain word of meaning with their Uto-Aztecan partner.[[ref:data/lab/setting/uto_aztecan/stubbs2025.json]]

Then I shuffled them. Within each strand I paired every Near Eastern word with a Uto-Aztecan word
from a different example, 10,000 times, and counted how many still follow his table at every
consonant. About 6 of 253 do, against 135 as he paired them (p under 0.0001). That is no surprise, because he
picked each pair to fit. What the shuffle measures is the table itself: about 2 in 100 random
pairings pass it at every consonant. That sounds strict. But a Hebrew dictionary has about 5,000
words, and 2 in 100 of 5,000 is the 46 rivals in the table above. The table only becomes selective once
meaning is added. That is what the check of the random sets found too.[[ref:data/lab/setting/uto_aztecan/stubbs2025.json]]

Last, did he revise them? For 248 of the 284, both the Near Eastern consonants and the Uto-Aztecan
form are the ones in the 2015 set of the same number. For the other 36 my check could not find the
same form in the 2015 set. That is sometimes a different form he now prefers, and sometimes only
a spelling the check can't match.[[ref:data/lab/setting/uto_aztecan/stubbs2025.json]] So the
2025 book restates the 2015 case. It does not rebuild it.

So the newest book changes nothing above. His table is the same. His own showcase keeps his table
about as often as a random draw of his sets, and its strength is the same as before: close
meanings, not tight sounds. Someone who reads the book as an ancient record would have expected his
best examples to stand out from his average, and they don't. Someone who reads it as written in the
1820s, with no contact, would have expected exactly this. But it is also what a real layer with
messy sound changes would look like, so it doesn't settle the question.

**What I tried.** The test linguists use, Kessler's. Turn each word into its broad consonant class.
Count how often the classes line up across shared meanings. Then shuffle the meanings 10,000 times
and see if the real lists line up better than the shuffled ones. Real loans should also show up more
in the meanings that are usually borrowed (trade words) than in the ones seldom borrowed (body
parts). And his own index says how big the layer should be: for Yaqui's 663 meanings, it gives a
Semitic or Egyptian source for 340.

**The check.** Before trusting it on Stubbs, it had to pass on pairs where the answer is known.
Hebrew and Arabic, which share a parent. Six pairs that borrowed heavily: Finnish and Swedish, English
and French, Yaqui and Spanish and others. And eight pairs that never met: Yaqui against Finnish,
Japanese, Korean and more. It had to pass at each list size I meant to use.

I wrote the card and fixed the settings minutes before the run, but did not commit them first. A
machine shutdown followed. So the file times are the only record that the rules came before the
numbers.

**It mostly failed.** Open word lists for the ancient languages are short: 26 to 38 meanings for
Aramaic, Late Egyptian and Stubbs's reconstructed Proto-Uto-Aztecan. At those sizes, and up to 115,
the test could not even find Hebrew and Arabic, except once at 87. It passed at one size, the long
lists (663 meanings), and only just. At 629 meanings, 34 fewer, it missed, because English and French
came out with the borrowing lean the wrong way. And at 663 one never-met pair, Yaqui and a Quechua
dialect, did come out as related. That was within the one allowed, and the likely cause is Spanish
loans left in the Quechua list, though I have not checked.

So I did not change the test after it failed. I did what the card said: score only at the size
where the check passed, and say "cannot tell" everywhere else. That is eleven of the twelve
comparisons, Yaqui against Hebrew at 629 among them.[[ref:data/lab/setting/uto_aztecan/result.json]]

**The result.** The one comparison that could be scored was Yaqui against Coptic, the last stage of
Egyptian. Nothing. The real lists lined up no better than shuffled ones (p = 0.49). The meanings
where loans usually fall showed no lean at all. When I planted fake loans in unrelated pairs at a
quarter of his predicted size, 85, the test found them every single time.[[ref:data/lab/setting/uto_aztecan/result.json]]

| Comparison | List size | Check at that size | Answer |
| --- | --- | --- | --- |
| Yaqui against Coptic | 663 | passed, barely | no layer of the size his index implies (but see below: blind at the 49 Egyptian loans he claims for Yaqui) |
| Yaqui against Biblical Hebrew | 629 | missed | cannot tell |
| The other ten (Late Egyptian, Aramaic, Proto-Uto-Aztecan, the family together) | 26 to 115 | missed | cannot tell |

**What it means, and what it doesn't.** A layer of hundreds of Egyptian words in Yaqui, the size his
index implies, should have shown up, and it did not. That is the one firm thing. Two limits on it.
The 340 counts meanings with a Near Eastern source anywhere in the family, not words Yaqui itself
carries from Egyptian. If Yaqui has fewer than about 85, this test does not speak to it. And my fake
loans follow a perfectly regular rule, which real loans do not, so finding them every time
overstates how well the test would find real ones. Coptic is also only a stand-in for the Egyptian of
600 BC, and its words were first matched to meanings by gloss, by a rule (checked below). Even a positive
result would not have said who, when, or by what route. For the other eleven, the honest answer is
that open word lists this short cannot settle the claim either way.

**Checking the dictionary matches.** The rule matched a Hebrew or Coptic dictionary word to a
meaning when one of its English glosses was the meaning's name. That is loose: a Hebrew word glossed
"violent; deadly; brave" gets matched to "brave", though its everyday sense is fierce. So a model
read every match (simulated) and said whether the word's everyday meaning really is that meaning:
1,979 questions, run on 28 November.

| Dictionary | Matches by the rule | Read as right |
| --- | --- | --- |
| Biblical Hebrew | 970 | 550 (57%) |
| Coptic | 1,009 | 691 (68%) |

Close to half the Hebrew matches and a third of the Coptic ones were loose. I then ran the whole
test again with only the matches read as right. Yaqui against Coptic falls from 663 meanings to 470,
the check still passes at that size, and the answer stays the same: no layer of the size his index
implies (p = 0.30, against 0.49 before). The other comparisons stay "cannot tell". So the first
result did not lean on the loose matches.[[ref:data/lab/setting/uto_aztecan/mappings.json]]

**A second reading of the matches.** That reading was one model's. So a second model, opus, read a
random 300 of the same questions blind: 150 Hebrew and 150 Coptic, worded exactly the same. I set
this up after I'd seen the first model's answers, and it is a model's reading, not a person's. The
two agreed on 87.6% (Cohen's kappa 0.74, where 0 is chance and 1 is perfect). Hebrew 89% (kappa
0.78), Coptic 86% (0.69). They called about the same share right: 61% for the first model, 62% for
the second. One Hebrew item, the word for "know", got four answers that put the NO at the end
instead of the start. My reading rule can't parse that, so it's left out. Two models from the same
family can share blind spots, so this shows the reading is consistent, not that it's
correct.[[ref:data/lab/setting/uto_aztecan/mappings_agree.json]]

**How big is the layer in Yaqui itself?** The 340 above was never really a Yaqui number. It counts
the meanings his index gives a Near Eastern source anywhere in the family. So I counted the sets
that actually cite a Yaqui word. 334 of his 1,522 do. Sorted by strand with the same rule as
before: 97 Egyptian, 108 Semitic, and 129 the rule can't place. A Coptic list can only show the
Egyptian ones. Inside the 663 meanings of the Yaqui-Coptic test, his Egyptian-strand Yaqui sets
claim 49 meanings. All his Yaqui sets together claim 161.[[ref:data/lab/setting/uto_aztecan/yaqui_planted.json]]

Then I planted a fake layer of 49 into the real Yaqui list, built as close as I could to what he
describes. At each of his 49 meanings I swapped the Yaqui word for a loan made from the Coptic
word, through his own Egyptian sound table. Where his table allows more than one outcome for a
sound, a dice roll picked one. I ran the same test, unchanged, and counted a find only if it would
have survived the correction for twelve comparisons that the real result faced (p under 0.01
divided by 12). Five seeds, 200 plantings each.

| Planted layer | Size | Found |
| --- | --- | --- |
| His Egyptian-strand Yaqui meanings, his table | 49 | 0 of 1,000 |
| Sonora Yaqui only | 43 | 0 of 1,000 |
| Every Yaqui set, as if all were Egyptian | 161 | 1,000 of 1,000 |
| 49 at random meanings, his table | 49 | 3.7% |
| 49 at random meanings, the old perfectly regular swap | 49 | 13.5% |

Zero is a strange number, so I looked before believing it. It isn't a bug. His Egyptian table
keeps most first consonants in the same sound class: an s stays an s, a p stays a p. So the
planted loans really do line up with the Coptic words. But 49 words in 663 is 7% of the list. It
lifted the test's score from 80 to about 104, where chance alone sits around 81, give or take 13.
To clear the corrected bar it needed about 120. His meanings also bunch on the s-sounds, the
commonest class, which makes them harder to see than 49 random ones.

So the Yaqui-Coptic "no" has to be read narrowly. It rules out a layer the size of everything he
cites for Yaqui. It does not rule out the Egyptian layer he actually claims for Yaqui. At that size
the test is blind. I wrote above that a layer under about 85 was not addressed. The number he
claims turns out to be 49.[[ref:data/lab/setting/uto_aztecan/yaqui_planted.json]]

**A check for the short lists.** The old check asked the test to find Hebrew and Arabic, and real
borrowing pairs, at their own natural strength. On a 30-word list that is a handful of words, and
nothing finds it. That's a fact about short lists, not about Stubbs. A "no" on a short list needs
something narrower. If his layer were there at the size he says, would the test see it? And does it
stay quiet when nothing is there?

I looked for longer lists first. The only long Proto-Uto-Aztecan list I hold is his own vocabulary,
written by the man whose claim is being tested, and revised after the claim. Biblical Aramaic in
Strong's is a few hundred words. The Late Egyptian corpus I have is glossed in German, with no
mapping to a word list. None of those is a neutral list for the same comparison. So I measured the
test's power on the lists the comparisons actually use.

This time the known answers are real loans, not made-up ones. The World Loanword Database marks
each borrowed word and where it came from. I took thirteen pairs where the borrower and the lender
are unrelated: seven languages of the Americas that borrowed from Spanish (Yaqui among them), Romani
from Hungarian, Japanese from Chinese, Sakha and Kildin Saami from Russian, Swahili and Kanuri from
Arabic. For each comparison I built lists of the same length, with the same share of loans his sets
claim, 50 times per pair, and ran the test. I counted his claim from the sets of the matching strand
only: Semitic sets for Hebrew, Arabic and Aramaic, Egyptian ones for Late Egyptian and Coptic. For
the comparisons that sum 46 varieties, I summed the seven Spanish borrowers against Spanish, the
same shape. To pass, the test had to find the real loans in 80% of draws at the corrected bar, and
fire on no more than 5% of draws with no loans in them. I wrote all that down before running it.

| Comparison | List size | Loans he claims (matching strand) | Real loans found | No-loan draws flagged | Check |
| --- | --- | --- | --- | --- | --- |
| Yaqui vs Biblical Hebrew | 629 | 54 | can't be built: too few native words at 629 | 19% | missed |
| Yaqui vs Late Egyptian | 34 | 4 | 0% | 1.6% | missed |
| Proto-Uto-Aztecan vs Hebrew, Aramaic, Late Egyptian, Coptic | 26 to 33 | 8 to 10 | 0.2% to 1.2% | 0.9% to 2.3% | missed |
| 46 varieties vs Hebrew, Arabic | 87, 115 | 40, 42 | 100%, 98% | 12% | missed |
| 46 varieties vs Aramaic, Late Egyptian, Coptic | 34 to 38 | 11 to 12 | 6% to 18% | 2% to 8% | missed |

None passed. All eleven stay "cannot tell", and none was scored.[[ref:data/lab/setting/uto_aztecan/short_list_check.json]] The misses go two ways. On the
short lists the test stays quiet when it should, but it's blind to eight or ten loans in thirty
words. On the longer Hebrew and Arabic frames it found the real loans almost every time, but it
also fired on 12% of the Spanish frames with no flagged loans in them. Those languages have lived
next to Spanish for 400 years, and maybe not every Spanish word is flagged. I didn't check. Either
way, a test that fires one time in eight on nothing can't give a "yes" or a "no". At 629, the
never-met pair Yaqui and Quechua fired in half the draws, the same Spanish-loan problem seen before.

One more number, so nobody can say I hid it. Had I counted his claim the old way, every set in the
family whatever its strand, the 46-variety check against Aramaic would have passed (98% found, 2%
false). But I wrote down beforehand that the matching-strand count decides, because an Egyptian set
says nothing about Aramaic. So that one stays "cannot tell" too.[[ref:data/lab/setting/uto_aztecan/short_list_check.json]] Switching counts after seeing one
pass would be the bar-moving I said I wouldn't do.

So, after all this, the word-list test can't say whether the layer he claims is there, in any of
the twelve comparisons. Yaqui against Coptic rules out a layer as big as everything he cites for
Yaqui, and that is all it rules out. The firmer result is still the one from his own rules: they
find look-alikes in languages that never met Uto-Aztecan about as often as in Hebrew.

One limit stays: no neutral, longer open word list exists for Proto-Uto-Aztecan, Aramaic or Late
Egyptian (the only long Proto-Uto-Aztecan list is Stubbs's own, revised after his claim), and the
short open lists can't settle the claim either way, even checked with real loans.

### Hebrew words, and "parents" (BOM-132)

**The claim.** A reader of the first paper, in November 2026, pointed at 2 Nephi 28 and at the
phrase "our first parents" in the Book of Mormon. Biblical Hebrew, he wrote, had no word for "parents". It said
"father and mother", as in the commandment "Honour thy father and thy mother". So a line about
"parents" could not have stood in the Hebrew of Nephi, a writer from Jerusalem around 600 BC, and
English words like it show an English author. It is an old kind of argument, usually made one word at
a time.

**Why it would matter, and what it assumes.** The argument assumes that the English follows the
original closely, word for word. A translator is always free to put "father and mother" into English
as "parents"; English has the word. So one word proves little on its own. What could matter is a
pattern: whether the book's English, taken as a whole, stays close to the English that translators of
Hebrew actually wrote, or drifts towards the ordinary English of the 1820s.

**What each reading expects.** For readers who take the book as an ancient record translated by the
gift of God, there are two main views of how the English came about. On the "tight" view, Joseph
Smith read off an English text given word for word. That text might be expected to read like a
translation from Hebrew, close to the Old Testament's English, but nothing requires it to copy a
Hebrew phrase word for word where English has a single word. On the "loose" view, he put the meaning
into his own words, and "parents" would be his word, whatever the plates said.

For readers who take the book as written in the 1820s, the author wrote in Bible style but in his
own vocabulary. That reading expects the book to use words the Old Testament never uses, more of
them than a real translation would, and "parents" would be one of them.

So two counts: how far the book's whole vocabulary sits from the King James Old Testament, against
real translations and against imitators; and, for the reader's own word, what translators of Hebrew
in the period actually wrote.

**Their way first: the one word.** The reader's example checks out in King James English. "Parents"
is in the 39 books of the King James Old Testament 0 times. It is in the New Testament 21 times and
in the Apocrypha 8, all translated from Greek. "Father and mother" is in the Old Testament 20 times.

The one place a reader might look for a Hebrew noun is Genesis 49:26, "the blessings of my
progenitors". The Hebrew word there comes from a verb meaning "to conceive"; elsewhere the King James
gives that verb as "conceived" 32 times and as "progenitors" only here. Neither of the two standard
dictionaries of biblical Hebrew used here (Brown-Driver-Briggs and Strong's) glosses it "parents".
Two Hebrew verbs do have "parent" in their definitions: *yalad*, "to bear or beget", and *aman*, which
Strong's gives as "to bring up, as a parent". So biblical Hebrew comes at the idea through verbs, not
a noun. His example holds.

**What I added: every word.** For any English text, count how many of its words per 10,000 never
appear in the King James Old Testament, the only part of the King James Bible translated from Hebrew.
A writer turning Hebrew into Bible English should stay close to it. Names are left out, and so are the
chapters where the book quotes Isaiah or the Sermon on the Mount at length.

The parts of the book set before Christ were put beside real translations (the Book of Jasher, a
medieval Hebrew book translated in 1840; Charles Thomson's 1808 Old Testament, translated from the
Greek; Whiston's Josephus, also from Greek), beside imitations written in Bible style (*The Late War*,
Ethan Smith's *View of the Hebrews* and others), beside 300 sermons of 1800 to 1829, and beside Joseph
Smith's other texts. Then, word by word, the Hebrew under each word was looked up, using a King James
text tagged with Strong's numbers and lined up against the Hebrew Bible. That alignment puts 99.3
percent of 211,336 tags in the right Hebrew verse.

**The check.** Before the book could be scored, the count had to tell Bible English from Hebrew from
Bible English from Greek. Each Old Testament book, measured against the rest of the Old Testament, had
to score below every New Testament and Apocrypha book.

**When it failed, why, and what changed.** It missed. As groups the two sides separated well, but book
by book they overlapped. Proverbs, Job and the prophets have rare words of their own, and the lowest
Greek-side scores were tiny books like 2 John, 285 words, too short for a steady rate.

So the second design compared equal blocks of 5,000 words instead of whole books. That missed too, but
only on the Apocrypha (0.938 against a bar of 0.95, where 1 is perfect separation), while the New
Testament side passed easily. The Apocrypha blocks that scored low were 1 Maccabees, Judith and 1
Esdras: books first written in Hebrew or Aramaic and only later in Greek. The count was right about
them, and the Apocrypha is not a clean Greek-side group.

The third design dropped the Apocrypha from the bar. Since the New Testament side had already been seen
to pass, it added a second known answer not yet measured: Young's Literal Translation (1862), a
different translator working from the same Hebrew and Greek. If the count tracks the source language,
Young's Old Testament has to score low and his New Testament high. It did. King James: 0.97, and every
Old Testament block below the New Testament median. Young: 0.96, and again every Old Testament block
below. Split by the language each was first written in, the Apocrypha came out as the miss suggested:
books first written in Hebrew or Aramaic around 86, books first written in Greek around 216.

**The result: the whole vocabulary.** Words outside the King James Old Testament, per 10,000, median
over 5,000-word blocks:[[ref:data/lab/translation/hebrew_vocabulary/result3.json]][[ref:data/lab/translation/hebrew_translators/result.json]][[ref:data/lab/translation/hebrew_vocabulary/check3.json]][[ref:data/lab/translation/hebrew_translators/check.json]]

<!-- fig:bom132_vocabulary -->

| Text | Median |
| --- | --- |
| King James Old Testament (each block against the rest) | 25 |
| King James New Testament | 118 |
| 3 Nephi, outside the quotation chapters | 150 |
| Book of Jasher (1840, from Hebrew) | 184 |
| **Book of Mormon, parts set before Christ (36 blocks)** | **199** |
| Book of Moses manuscripts | 190 and 240 |
| Thomson's Old Testament (1808, from Greek) | 320 |
| Josephus, *Antiquities* I to XI (from Greek) | 450 |
| Bible-style imitations, all ten with a block | 456 or more |
| Joseph Smith's 1828-1831 revelations (Revelation Book 1) | 594 |
| *The Late War* (1816) | 915 |
| Sermons of 1800 to 1829, median of 300 | 1,389 |
| *View of the Hebrews* (1825) | 1,397 |

The book sits among the translations, just above Jasher (not a real difference: p = 0.32) and below the
two from Greek. Every imitation is more than twice as far out, and 298 of the 300 sermons are further
out than the book.

**The result: "parents".** The reader's own word goes the other way. Count "father and mother" against
"parent(s)":

| Text | "father and mother" | "parents" |
| --- | --- | --- |
| King James Old Testament | 20 | 0 |
| Jasher (from Hebrew) | 16 | 2 |
| Thomson's Old Testament (from Greek) | 21 | 2 |
| **Book of Mormon before Christ** | **2** | **20** |
| Josephus (from Greek) | 5 | 48 |
| King James New Testament | 12 | 21 |
| Sermons, pooled | 331 | 4,726 |

On this habit the book sits with the Greek-sourced texts and the sermons, not with the Old Testament.

That raises a fair question. Did translators of Hebrew in the period ever write "parents", when the
Hebrew had "father and mother" or "those who bore him"? Every place in the Hebrew Bible where a
person's two parents are named was collected, 72 of them: 49 verses saying "father and mother", 9 lines
setting the two in parallel, and 14 uses of the verb "to bear" for a parent. Each place was then found
in English translations made from the Hebrew between 1778 and 1876, and what each translator wrote was
sorted. The check: the sorting rule had to agree with a reading by hand of all 72 King James places,
and it did, 72 of 72.

| Translator, from Hebrew | Places found | Wrote "parents" |
| --- | --- | --- |
| King James (1611) | 72 of 72 | 0 |
| Boothroyd (1824) | 65 of 72 | 0 |
| Leeser (1853) | 69 of 72 | 0 |
| Julia Smith (1876) | 55 of 72 | 0 |
| Geddes (1792-1807), Lowth, Blayney, Newcome, Sharpe (parts of the Bible) | 52 of 62 | 0 |
| Bellamy (1818, Genesis to Deuteronomy only) | 12 of 19 | 0 |
| Young (1862) | 72 of 72 | 1 (Zechariah 13:3) |
| Thomson (1808, from the Greek) | 60 of 72 | 1 (Esther 2:7, where the Greek has its own word for parents) |

At Zechariah 13:3, where the Hebrew says "his father and his mother, those who bore him", everyone but
Young writes "that begat him" or close to it. Young's literal translation is the one place a translator
of the Hebrew Bible reaches for "parents": 1 in 397 places found. Bellamy, at Genesis 49:26, keeps the
King James "my progenitors".

Translators of later Hebrew are different. The Hebrew of the rabbis, written centuries after the Bible,
has a noun for parents, *horim*, made from the same verb "to conceive" as Genesis 49:26. Its English
translators use "parents" freely: Townley's Maimonides (1827), 21 "parents" to 1 "father and mother";
Wotton's Mishnah (1718), 10 to 5; Levi's prayer book (1794-96), 16 each. Jasher, a medieval book written
in biblical style, goes the Bible's way, 2 to 16.

<!-- fig:bom132_parents -->

The words the book uses most that the Old Testament never does show the same thing. They are church,
forever, judgement, resurrection, expedient, baptized. Several are spelling ("forever", "judgement",
"wo"). The rest are New Testament and church words. For "church", "resurrection", "baptized", "gospel"
and "charity", no Hebrew word carries that meaning in the dictionaries at all.

**Reading the top-50 table again.** Some of the book's most frequent "outside" words are not new
words at all. "Forever" is the Old Testament's "for ever" run together; "judgement" is its
"judgment" with an extra e; "wo" is "woe". So the 50 words were read again, blind, by two AI models,
one after the other, each sorting every word into a real word the Old Testament lacks, a spelling
of one it has, another form of one it has, or scanning noise. This is simulated judging, a model's
reading, not a person's. The two agreed on 43 of the 50 (kappa 0.71): 31 real words, 7 spellings
(forever, judgement, judgements, wo, seashore, inquire, inquired), 4 other forms (engraven,
happiness, partake, shewn) and one piece of noise ("c", from "&c.").[[ref:data/lab/translation/hebrew_vocabulary/whats_left.json]]

With those twelve read as Old Testament words in every text, the count barely moves:[[ref:data/lab/translation/hebrew_vocabulary/whats_left.json]]

| Text | Median before | Median with the 12 read as inside |
| --- | --- | --- |
| **Book of Mormon, before Christ** | **199** | **179** |
| Jasher (1840, from Hebrew) | 184 | 183 |
| Thomson's Old Testament (from Greek) | 320 | 312 |
| Josephus, *Antiquities* I to XI | 450 | 443 |
| *The Late War* (1816) | 915 | 914 |
| *View of the Hebrews* (1825) | 1,397 | 1,388 |

The book drops from just above Jasher to just below it. The order does not change.

**Setting aside Bible paraphrase by meaning.** The count leaves out the long quotations, but a
sentence can follow a Bible verse closely without quoting it, and every such sentence pulls the
book towards the King James. To catch those, every 40-word stretch was scored by meaning, with the
study's search model, against every verse of the King James Bible. A stretch that sits closer to an
Old Testament verse than to any New Testament verse, by more than a set margin, was set aside. The
margin was fixed first on Thomson's translations, which say the Bible's things in other words: it
had to flag his Old Testament and not his New. It did (AUC 0.996; 97.5 percent of his Old
Testament stretches flagged, 5 percent of his New).[[ref:data/lab/translation/hebrew_vocabulary/whats_left.json]]

Then it was run on the book and on everything it is compared with, except the two Bible texts
themselves. It set aside far more than paraphrase. It took 3,668 of the book's 5,200 stretches (71
percent), but also 92 percent of Jasher, 80 percent of Josephus's Old Testament history, 75 percent
of *The Late War* and 69 percent of *View of the Hebrews*. In Bible-style English, nearly everything
sounds more like the Old Testament than the New, so the instrument removes the style along with the
borrowing. What is left still keeps its order:[[ref:data/lab/translation/hebrew_vocabulary/whats_left.json]]

| Text | Words left | Median of what is left |
| --- | --- | --- |
| **Book of Mormon, before Christ** | **59,384** | **230** |
| Thomson's Old Testament (left whole) | 577,172 | 320 |
| Jasher (1840) | 13,031 | 471 |
| Josephus, *Antiquities* I to XI | 56,014 | 536 |
| Joseph Smith's revelations, 1828-1831 | 29,694 | 586 |
| *The Late War* (1816) | 13,368 | 994 |
| *View of the Hebrews* (1825) | 31,075 | 1,462 |

The book's least Bible-like third still uses fewer words from outside the Old Testament than any
other text here, translations included. Short paraphrase is not what keeps its count low.

**More habits like "parents".** "Father and mother" is one place where the Hebrew Bible needs a
phrase and English has a word. To find others, every word that the King James Old Testament never
uses and that the book uses at least three times before Christ, or the New Testament and Apocrypha
five times, was put to the same two models: 420 words. For each, does the Hebrew Bible say it with
one word, a fixed phrase, or not at all, and if a phrase, what does the King James print? The two
agreed only moderately (kappa 0.53). And the first model failed the check set before it ran: it said
the Hebrew Bible has no way to say "parent" or "grandfather", where the King James prints "father
and mother" and "father's father". The second model got both. So the list is a description, not a
result.[[ref:data/lab/translation/hebrew_vocabulary/whats_left.json]]

A habit was listed when both models called it a phrase and the phrase stands at least three times in
the King James Old Testament. Fourteen did: endless and "no end", numberless and "without number",
unknown and "not known", citizens and "men of the city", cousin and "uncle's son", unquenchable and
"shall not be quenched", and eight more. Each text's single words against the phrases, pooled:[[ref:data/lab/translation/hebrew_vocabulary/whats_left.json]]

<!-- fig:bom132_habits -->

| Text | Single word | Phrase | Single word's share |
| --- | --- | --- | --- |
| King James Old Testament | 0 | 126 | 0% |
| Young's Old Testament | 1 | 198 | 1% |
| Jasher (from Hebrew) | 2 | 31 | 6% |
| Thomson's Old Testament (from Greek) | 24 | 101 | 19% |
| Book of Moses, manuscript 2 | 5 | 15 | 25% |
| Joseph Smith's revelations, 1828-1831 | 8 | 15 | 35% |
| King James New Testament | 80 | 29 | 73% |
| **Book of Mormon, before Christ** | **72** | **24** | **75%** |
| *The Late War* (1816) | 31 | 9 | 78% |
| Josephus, *Antiquities* I to XI | 69 | 18 | 79% |
| Sermons of 1800 to 1829, pooled | 8,635 | 1,341 | 87% |
| *View of the Hebrews* (1825) | 18 | 1 | 95% |

"Parents" was no accident. Across fourteen habits the book takes the single English word three
times in four, like Josephus, the New Testament and *The Late War*, and unlike Jasher, Young or the
King James Old Testament. The second model's own longer list, 23 habits with "parent" among them,
read after the first model's miss and so post hoc, gives the same picture: the book 62 percent,
Jasher 40, Thomson 11, Young 4.[[ref:data/lab/translation/hebrew_vocabulary/whats_left.json]] Joseph Smith's revelations and his
reworking of Genesis, by contrast, sit nearer the Old Testament than the book does, at 35 and 25
percent.

**What it means, and what it doesn't.** The two results point in different directions, and both are
real.

On the whole vocabulary, the parts set before Christ stay as close to the Old Testament's English as a
real translation from Hebrew does, and far closer than anyone imitating the Bible in the period
managed: *The Late War* and *View of the Hebrews* are about five and seven times further out. That is what the
believing reading expects of a translation. It is not what the 1820s reading predicts by default. But
the count cannot tell a translator from an author who knew the Old Testament's English very well;
both would score low. It is not short Bible paraphrase that keeps the count low: with the stretches
nearest the Old Testament set aside, the rest still scores below every translation. And Jasher, the
nearest translation, was itself made in 1840 in King James style.

On "parents", on the church words and on the other habits of the same kind, the book does what the
English of its own day does. Translators of the Hebrew Bible in the period kept "father and mother",
with one exception in about 400 places; the book reverses it, 20 to 2, the way English writers and
translators of much later Hebrew do, and it takes the single English word over the Hebrew phrase
three times in four across fourteen such habits. On the
loose view and on the 1820s reading, that is simply the English speaker's word. On the tight view, it
means the English given was freer than the period's translators of Hebrew were, which the view allows
but does not predict. What the count cannot settle is the reader's own premise: whether Nephi's
original, in Hebrew or "reformed Egyptian", had a noun or a phrase there is not something the English
can show.

### 2 Nephi 28 and the books a reader named (BOM-130)

**The setting.** In the 1820s one of the loudest religious arguments in New England and New York
was over Universalism: the teaching that God will in the end save everyone. Some Universalists
held that the wicked are punished for a time after death and then saved. Others, led by the Boston
preacher Hosea Ballou, came to deny any punishment after death. Their opponents answered that
such a doctrine took away the reason to live a good life. Joseph Smith's family knew the argument
at first hand: his father and grandfather joined a Universalist society formed in Tunbridge,
Vermont, in 1797 (Richard Bushman, *Joseph Smith: Rough Stone Rolling*, 2005).

2 Nephi 28 reads like an answer to that argument. Nephi foretells people who "shall say, eat,
drink, and be merry; nevertheless, fear God, he will justify in committing a little sin", and "if
it so be that we are guilty, God will beat us with a few stripes, and at last we shall be saved in
the Kingdom of God" (verses 7 and 8, in the 1830 wording). A little later the devil tells them "there is no hell".

**The claim.** A reader of the first paper (2026) argued that the chapter is an anti-Universalist
tract in King James dress, and named four books to set beside it:

- *Scripture Inquiry into the State and Condition of Mankind* (1828), a book from the debate;
- Stephen Chapin's farewell sermon, *The Immoral Tendency of Error in Sentiment* (Hillsborough,
  New Hampshire, 1809);
- the memoir of George Richard Casse, a sailor held prisoner in France, printed in London in 1828,
  which quotes "Let us eat, drink, and be merry, for tomorrow we die";
- *The Life and Morals of Epicurus*, a copy of which, the reader noted, Joseph Smith later gave to
  the Nauvoo library.

**What the claim would mean.** "This chapter sounds like the debate" and "this chapter was written
from these books" are two different claims. The first is about subject. The second is about
sources, and it makes a prediction: a book that was used should sit closer to the chapter than
other books on the same subject do. It might share wording, or at least come out nearer in
meaning than its neighbours in the debate.

**What each reading expects.** Here the two readings agree more than usual. For believing readers
the chapter is Nephi's prophecy, about 550 BC, of the churches of the last days, the time when the
book would come forth. A prophecy aimed at 1830 is expected to name the errors of 1830. Readers who
take the book as written in the 1820s expect the same thing for a different reason. So a chapter
near the Universalism debate is what both readings predict. They part on the named books. If the
author worked from them, they should stand out. If the chapter answers the debate without them,
whether as prophecy or as one man's reply to the arguments around him, they should look like any
other book in it.

**Their way first.** The reader gave the books, not a method: read them side by side and the
likeness shows. A side-by-side reading can't be rerun. What can be done is to ask his question of
the whole library.

**What I did.** The method of the claimed-sources test (BOM-126), pointed at one chapter: modern
2 Nephi 28, 1,186 words once its King James quotation is set aside. Two measures:

1. **Rare phrases.** The chapter has 128 four-word runs that are rare in the library. How many does
   each of 204,520 works share with it?
2. **Meaning.** Which passages, among 221,327 works, are nearest the chapter in meaning?

Each named book gets a place on both. So does every work whose title names universal salvation or
endless punishment: 911 from 1780 to 1829, and 41 from 1640 to 1779. They are the yardstick: a
named book has to beat its own crowd, not just the library. As a decoy, a war chapter of Alma,
which has nothing to do with Universalism, goes through the same searches.

**The check.** Ten passages from ten known books were planted in the chapter. Each planted book had
to rise into the top 1 percent. All ten did, on both measures: ranks 1 to 33 on rare phrases, 95 to
954 on meaning. And a chapter-length window of *The Late War* (1816) put the library's nine other
printings of that book in places 1 to 9.

**The result.**[[ref:data/lab/reruns/nephi28_sources/result.json]][[ref:data/lab/reruns/nephi28_sources/check.json]]

| Book | Rare phrases shared (of 128) | Nearest in meaning | Against the Universalism works |
| --- | --- | --- | --- |
| *Scripture Inquiry* (1828) | 0 | top 1.15 percent (rank 2,548) | closer than 97 percent of them |
| Chapin's farewell sermon (1809) | 0 | top 15 percent | closer than 42 percent |
| *Life and Morals of Epicurus* (1822) | 0 | top 16 percent | closer than 36 percent |
| Casse's memoir (1828) | 0 | top 28 percent | closer than 8 percent |

None of the four shares a single rare phrase with the chapter. Casse does print the joined saying
("My motto now was, 'Let us eat, drink, and be merry, for tomorrow we die'"), but that one line is
all he has in common with it.

*Scripture Inquiry* is the one that looks close. But the decoy gives it away. The Alma war chapter
also puts *Scripture Inquiry* in its top 3 percent, ahead of 96 percent of the Universalism works.
A book that is near a chapter about battles is near the Book of Mormon's religious voice in
general, not near this chapter.

The debate as a whole does sit near the chapter. The middle Universalism work is in the chapter's
top 13 percent; for the decoy it is in the top 22. And 22 of them reach the chapter's top 1
percent, against 4 for the decoy.

<!-- fig:bom130_closeness -->

**What it means, and what it doesn't.** The chapter's subject is the Universalism debate, and the
library confirms it: writing from that debate sits nearer this chapter than to an unrelated one.
Both readings expected that. The reader's specific books do not stand out from that writing. None
shares a rare phrase, and none is closer than ordinary works on the same question once the decoy is
taken into account. On this evidence they are not sources.

What it can't do is separate the two readings. A chapter that sits in the debate without borrowing
from any one book of it fits a prophecy addressed to that debate. It fits as well a writer who knew
the arguments from sermons, conversation and family, and wrote his own answer. And a book can be
used without leaving shared phrases or close passages; these measures would miss borrowing of a
single idea.

**What's left.** Nothing for these four books. A verse-by-verse comparison with Chapin's sermon, a
different question, is the next test (BOM-135).

### 2 Nephi 28 and a farewell sermon's outline (BOM-135)

**The setting.** In the 1820s one of the loudest religious arguments in New England and New York
was over Universalism: the teaching that God will in the end save everyone, so that punishment
after death is short or nothing. Its opponents answered that such a belief took away the reason to
live a good life. 2 Nephi 28 reads like a reply to it. Nephi foretells people who will say "God
will beat us with a few stripes, and at last we shall be saved", and a devil who tells them "there
is no hell".

**The claim.** A reader on Reddit (r/mormon, 2026) argued that 2 Nephi 28 follows the order of
argument of one particular sermon: Stephen Chapin's farewell sermon, *The Immoral Tendency of
Error in Sentiment*, preached at Hillsborough, New Hampshire, on 30 July 1809. Chapin's shape is
plain on the page: a doctrine, proved three ways ("This is evident, 1. From other passages of
scripture", "2. There is an invincible proneness in man", "3. Facts will confirm our doctrine"),
then a heading, "IMPROVEMENT", with seven numbered lessons.

**What the claim would mean.** A shared subject proves little; many people wrote against
Universalism. A shared order is a stronger sign. Two writers can each choose to argue that error
leads to sin, but making the same moves in the same sequence suggests one followed the other. The
wording test (BOM-130) found no shared rare phrase between the chapter and this sermon. Order is a
separate question: two texts can share no wording and still follow the same plan.

**What each reading expects.** If the chapter was composed in the 1820s by someone who knew this
sermon, its outline might follow Chapin's more closely than other sermons of the time. If the
chapter is a translation of Nephi's prophecy, there is no reason for it to follow an 1809 New
Hampshire sermon at all. Under a looser view of translation, in which Joseph Smith put revealed
ideas into his own words, the form of his English could follow the sermons he heard, but there is
still no reason for it to follow this sermon in particular. So the test separates "this sermon" from
"no particular sermon". It cannot separate composition from translation if the answer is "no
particular sermon".

One thing should be said before any number. "Doctrine, then numbered reasons, then numbered uses"
was the standard plan of a New England sermon from the Puritans on; the "uses" were often headed
"improvement". Many sermons of the time have Chapin's shape. That is why the comparison group
below is made of them.

**Their way first.** The reader read the two side by side. He did not set out which verse answers
which of Chapin's points, so I did that matching myself, the way he describes it, further down. I
also put his question in a form that can be checked against other sermons: does the chapter's
order of argument match Chapin's more than it matches other sermons of the time?

**What I did.** An AI model wrote an ordered outline of each text (simulated reading): at most 12
points, names replaced by roles, no titles, and nothing in the instructions about the claim, the
sermon or the Book of Mormon. The points of two outlines are matched by meaning and lined up in
order. A shuffle test asks how often a random order would line up as well.

Chapin's sermon went into a group of 60 pieces printed 1780 to 1829: 30 sermons, and 30 pieces
from the Universalism debate. *Scripture Inquiry* (1828), another book a reader named, went in too. The rule, set
before scoring: Chapin stands out only if he comes first in the group and the chance of his order
is 1 in 100 or less; he is a "no" if he falls outside the top tenth. As a decoy, a war chapter of
Alma goes through the same steps.

Two grains were planned. One outline per whole text, which is closest to the "three plus seven"
shape of the claim, decides. One outline per 2,000-word block is reported beside it.

**The check.** A method that claims to see order has to be shown to see it. One sermon from the
group was reworded by the model, block by block, keeping its order. The reworded copy had to find
its original first among the 60, with the chance of its order at 1 in 100 or less. The same copy
with its paragraphs scrambled had to fail.

**When it failed, why, and what changed.** The block version passed cleanly. The whole-text version
did not: the scrambled copy also matched its original's order (a chance of 3 in 1,000). Asked to
outline a whole text at once, the model lists the argument in its logical order, not in the order
the paragraphs stand on the page. Shuffle the paragraphs and much the same outline comes back. That
version could not see order, so it was not used for anything.

The fix kept the whole-text grain and took the order from the page. Each text went to the model
with a numbered marker every 100 words, and each point had to end with the marker of the place
where the text makes it. The points were then put in marker order, whatever order the model listed
them in. A scrambled copy has its paragraphs under different markers, so its order changes. Same
group, same rule. This version passed: the reworded copy found its original first of 60 (chance 3
in 1,000, 9 of 12 points lined up), and the scrambled copy did not (chance 0.83).

<!-- fig:bom135_order -->

**The result.** In the deciding version, Chapin's outline lines up with 1 of the chapter's 12
points. That puts him 41st of 61, at the middle of the group. No sermon comes near the bar.[[ref:data/lab/reruns/sermon_outline/result.json]][[ref:data/lab/reruns/sermon_outline/check.json]]

| 2 Nephi 28 against | Points lined up | Place of 61 | Chance of the order | Verdict |
| --- | --- | --- | --- | --- |
| Chapin, whole text with markers (decides) | 1 of 12 | 41 | 1.0 | no |
| Chapin, 2,000-word blocks (reported) | 3 of 12 | 4, tied with three others | 0.17 | cannot tell |
| *Scripture Inquiry*, whole text with markers | 1 of 12 | 41 | 1.0 | no |
| Best of the other 60, whole text with markers | 2 of 12 | 1, two tied | about 0.5 | |

The decoy puts these places in proportion. Chapin comes 5th of 61 for the Alma war chapter, higher
than he comes for 2 Nephi 28. A place near the top at this grain means little. In the block
version he is 4th, tied with three ordinary sermons, and three points lined up can't bring the
chance below about 1 in 6. When the model outlined the same 20 blocks a second time, the two
outlines agreed on a median of 92 percent of points.

**The matching, verse by verse.** The reader's own form of the claim is Chapin's three proofs
and seven lessons laid against the chapter's verses. Two models did that independently, without
seeing each other's answers (simulated judging by AI models, not a person). Each got the 32
verses of 2 Nephi 28, numbered, and one of Chapin's ten heads at a time, in full, and named the
verses that make the same point, or none.[[ref:data/lab/reruns/sermon_outline/verses.json]]

<!-- fig:bom135_verses -->

Nine of the ten heads find a verse, by both models. But they find the same few verses: most land
on verses 7, 8, 9 and 12.

| Chapin's head | Verses (sonnet) | Verses (opus) |
| --- | --- | --- |
| Proof 1: From other passages of scripture | 7, 8, 12 | 7, 8, 9, 12 |
| Proof 2: There is an invincible proneness in man to act as he thinks | 7, 8, 12 | 12, 14 |
| Proof 3: Facts will confirm our doctrine | 7, 8 | 7, 8, 9, 12 |
| Lesson 1: Then it is highly important men embrace the truth | 8, 9, 12 | 8, 9, 12 |
| Lesson 2: Why "demortalizers" seek "to subvert good, and to establish bad sentiments" | 7, 8, 22 | 7, 8, 21, 22 |
| Lesson 3: The importance of sentimental (doctrinal) preaching | 12 | 12 |
| Lesson 4: The importance of a critical examination of candidates for the ministry | 9, 12, 15, 31 | 12, 14, 15 |
| Lesson 5: The importance of catechetical instruction | none | none |
| Lesson 6: Good reasons to expect a day of unexampled wickedness | 9, 12, 16, 17 | 9, 12, 14, 15, 16, 17 |
| Lesson 7: Faithful preaching is "the great mean to correct the erroneous", so this town is in danger | 8, 12, 21, 22 | 8, 21, 22 |

Verse 7 is "Eat, drink, and be merry, for tomorrow we die"; verse 8, "fear God—he will justify in
committing a little sin"; verse 12, "because of false teachers, and false doctrine, their churches
have become corrupted".

They share one theme, wrong doctrine leads to wrong living, and the chapter states it in a few
verses near its start. Laid in Chapin's order, the verses go up and down. Sonnet puts 6 of the 9
matched heads in rising order, opus 5; a random order does as well 30 and 65 times in a hundred.
Chapin's fifth lesson, on catechising children, matches nothing. The two models agree well:
kappa 0.75 over every head-and-verse pair, and they agree on which heads match at all.

**The same matching, against the comparison group.** A match like this means something only
beside other sermons. So the same question went to every text in the group: each text's outline,
point by point, against the 32 verses. Both models again, blind to each other.[[ref:data/lab/reruns/sermon_outline/verses.json]]

Before reading the group, the matching had to pass a check set in advance: the chapter's own
outline must find its verses in order (at least 9 of 12 points, chance 1 in 100 or less), and the
Alma war chapter must match at most 3 points. The chapter's own outline passed easily with both
models: all 12 points matched, 12 and 11 of them in order, chance 1 in 1,000. The war chapter
passed with opus (2 points) but not with sonnet, which matched 4, mostly to verse 13 ("they rob
the poor"). By the rule set in advance, sonnet's reading is reported, not scored, and the verdict
below rests on opus and on the points where both models agree.

| 2 Nephi 28 against | Points matched (opus) | In order (opus) | Place of 61 (opus) | Chance of the order (opus) | Points matched (both models) | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| Chapin's outline | 3 of 12 | 2 | 4, tied with two | 0.85 | 2 of 12 | cannot tell |
| *Scripture Inquiry* | 1 of 12 | 1 | 7, tied with 14 | 1.0 | 1 of 12 | |
| Best of the other 60 | 6 of 12 | 4 | 1 | 0.40 | 2 of 12 | |
| The chapter's own outline (check) | 12 of 12 | 11 | | 0.001 | 12 of 12 | passed |

Most of the group matches nothing: under opus, 40 of the 62 texts (the 60, Chapin and *Scripture
Inquiry*) match no point at all. Chapin is among the few that match one or two points, and the points he matches are
the shared theme again: his "denying the resurrection leads men to live for pleasure" goes to
verse 7, "Eat, drink, and be merry, for tomorrow we die". That is 1 Corinthians 15:32, which
both texts draw on. By the rule set in advance, fourth place is inside the top tenth, so the
verdict is "cannot tell", not "no". But the order is nowhere near the bar: two points in order
is what chance gives, 85 times in a hundred.

**What it means, and what it doesn't.** On this measure, 2 Nephi 28 does not follow Chapin's order
of argument any more than it follows an ordinary sermon of the time. Laid out verse by verse, as
the reader proposed, his heads meet the chapter at one shared theme and in no particular order. The two make different moves.
Chapin argues that wrong belief leads to wrong living and proves it from scripture, from human
nature and from history. The chapter is a prophecy of proud churches and false teachers, with woes.
They share a theme, error in doctrine, and that shows up as a point in common, as it does with half
the group.

For the two readings, this removes one specific link. It leaves both where they were: a chapter
that matches no particular sermon fits a prophecy, and fits as well an 1820s writer who had heard
many sermons and followed none. The common sermon form itself is not tested here: Chapin is no
closer to the chapter than that common form is, and that is all. The outlines and matchings are
models' readings, and the models have surely read 2 Nephi 28 and commentary on it, so their
reading of the chapter may be tidier than their reading of an obscure sermon. The verse matching
was checked by a second model, not by a person.

If the reader sets out his own verse-by-verse matching, it can be run through the same check against
the same group in seconds.

### Joined Bible phrases (BOM-128)

**The setting.** In the 1820s one of the loudest religious arguments in New England and New York
was over Universalism: the teaching that God will in the end save everyone, so that punishment
after death is short or nothing. Its opponents said it let people sin without fear. 2 Nephi 28
reads like a reply. Nephi foretells people who "shall say, eat, drink, and be merry, for to-morrow
we die; and it shall be well with us", and others who add that "God will beat us with a few
stripes, and at last we shall be saved" (verses 7 and 8, in the 1830 wording).

**The claim.** A reader of the first paper (2026) picked out that first saying. In the King James
Bible its two halves are apart. "Eat, drink, and be merry" is the rich fool of Luke 12:19. "Let us
eat and drink; for to morrow we die" is Paul in 1 Corinthians 15:32, quoting Isaiah 22:13. By Joseph
Smith's day, the reader wrote, people had already joined them into one saying, and he quoted a
sailor's memoir that does exactly that: George Richard Casse, a prisoner in France in the
Napoleonic wars, printed in London in 1828 ("My motto now was, 'Let us eat, drink, and be merry,
for tomorrow we die'"). So, he argued, the book is using an English idiom of its own time, not the
Bible.

**What the claim would mean.** A joined saying is a fingerprint of its time if it was coined late.
If the two halves were first run together in, say, the 1790s, then a text that uses the joined
form was put into English after that. If they were already joined in the 1600s, the joined form
dates nothing.

**What each reading expects.** Readers who take the book as an 1820s work expect its English to
use the sayings of the 1820s. For believing readers it depends on how the translation worked. On a
"tight" view, in which the English was given word for word (Royal Skousen's reading of the
manuscripts), the wording is not Joseph Smith's own choice. On a looser view, in which he put the
sense into his own words, the idiom of his day is expected. And here the chapter frames these words
as what people "shall say" in the last days; a prophecy quoting the people of 1830 could well quote
them in their own idiom. So a late joined saying would fit the composition reading and the looser
believing readings, and would sit less easily with a tight one. An old joined saying would date
nothing for anyone.

**Their way first.** One example, from one book. The claim is easy to put to the whole library:
who joined the two phrases, and when?

**What I tried first: every blend in the book.** One example could be chance, so the plan was to
go further. Find every place in the Book of Mormon where two King James phrases sit within 25 words
of each other but never together in the Bible. Date each join by when the library's books first
carry it. Then compare the share of the book's joins that are new after 1750 with the same share in
books of the 1650s, 1740s and 1820s.

**The check, and why that plan was given up.** The finder came first. It had to find 100 joins
planted in ordinary prose and raise a false join in no more than 10 of 100 clean passages. At first
it took everyday English for Bible phrases ("to speak evil of", "in the ground at") and raised
false joins in 22. Keeping only phrases that are rare in a thousand non-religious books of the
period fixed that: all 100 planted joins found, false ones in 4.

The dating never passed. Books of the 1650s had to come out dated mostly to their own time, and
fewer than one join in ten of theirs dated after 1750. They did not, in any of three ways of
dating. The reason is the shape of the library. It holds 40,328 works from 1640 to 1699, 4,917 from
the whole of 1700 to 1779, and 195,062 from 1780 to 1829. "First seen in the library" mostly
measures how much survives from each decade, not when a phrase was born. Drawing equal samples per
decade left too little to date anything. Counting per thousand works still put many 1650s joins in
the 1790s, most likely because the divinity of the 1600s was reprinted and collected then. A
library this uneven can't give a first date for every blend in a book. So that part was set aside.

**What can be done is the reader's own question, by counting.** Which works print his pair, and
when? Every one of the library's 240,307 works was searched, word for word, with the Book of
Mormon's own copies left out. Spellings were counted as the same phrase: "to-morrow", "to morrow"
and "tomorrow", and "we die" or "we shall die" (the second is Isaiah's own wording). The chapter's
other joins were counted the same way.

| Join in 2 Nephi 28 | Works printing it | When |
| --- | --- | --- |
| "eat drink and be merry" + "for to morrow we die" | 41 | first in 1654 (John Cragge, *The Light of Gods Countenance*, with "we shall die"); 1650s 1, 1660s 1, 1670s 2, 1690s 2, 1730s 1, 1780s 1, 1790s 5, 1800s 3, 1810s 13, 1820s 12 |
| "dig a pit for" + either of those | 0 | |
| "seek deep to hide their" + "the blood of the saints" | 0 | |
| "be thrust down to hell" + "turn aside the just for a thing of nought" | 0 | |

<!-- fig:bom128_decades -->

Six of the 41 use another spelling. Five are English divinity of 1654 to 1691, which joins Luke's
words to Isaiah's "for to morrow we shall die". Only one has Casse's "tomorrow": William Fowle's
*True English Grammar* of 1827. With the Book of Mormon's own spelling the pair is first in 1695
(Samuel Morland, *The Urim of Conscience*). Per thousand works, the pair runs at 0.1 to 0.3 from
the 1790s on, highest in the 1810s. Among the
1790s holders is Thomas Scott's annotated Bible of 1792, whose notes warn against
"saying with the epicure, let us eat, drink, and be merry, for to-morrow we die".

**What it means, and what it doesn't.** The reader is right about his pair. By the 1810s and 1820s
it was a joined saying in print, and the book uses it that way. But it was not new. It was in print
by 1654, in the book's own spelling by 1695, and in a Bible commentary by 1792. It fits the 1820s, and it fits as well any time in the
century and more before. It does not date the chapter, and it does not separate the readings.[[ref:data/lab/reruns/joined_phrases/pair_table.json]][[ref:data/lab/reruns/joined_phrases/pair_table_variants.json]][[ref:data/lab/reruns/joined_phrases/check.json]]

The chapter's other joins appear in no other work in the library. Those are not borrowed idiom. They
are the chapter's own combinations, whoever made them.

The counts are a floor. Matching is still word for word apart from the listed spellings, so a
looser wording ("let us eat and drink and be merry") is not counted, and the library is what
HathiTrust, Harvard and the Text Creation Partnership hold, not everything printed.

### Luke 12, as Henry and Clarke read it (BOM-131)

**The setting.** In the 1820s one of the loudest religious arguments in New England and New York
was over Universalism: the teaching that God will in the end save everyone. Some Universalists
held that the wicked are punished for a time after death and then saved; their opponents said this
let people sin without fear. 2 Nephi 28 reads like a reply. Nephi foretells people who will say
"eat, drink, and be merry", and "if it so be that we are guilty, God will beat us with a few
stripes, and at last we shall be saved in the Kingdom of God" (verse 8, in the 1830 wording).

Both phrases come from Luke 12. "Eat, drink, and be merry" is the rich fool of verse 19. "Few
stripes" is from verses 47 and 48: the servant who knew his master's will and did not do it "shall
be beaten with many stripes", and the one who did not know "shall be beaten with few stripes".

**The claim.** A reader of the first paper (2026) said the chapter does not only borrow Luke 12's
words. It reads them the way the Bible commentaries of the day did, and he named two: Matthew
Henry's *Exposition* (first published in the early 1700s, and much reprinted) and Adam Clarke's commentary
(published from 1810).

**What the claim would mean.** Borrowing a verse's words shows only that the writer knew the
Bible. Borrowing a commentator's *reading* of the verse is a stronger link. If the chapter uses
Luke 12 in the sense Clarke gives it, where other commentators give another, then Clarke becomes a
candidate source for the chapter's ideas, not only its wording.

**What each reading expects.** If the chapter was written in the 1820s by someone who read Henry or
Clarke, it might follow their reading. If it is Nephi's prophecy, translated, it has no reason to
follow any English commentator, though on a loose view of translation the translator's own
understanding of the Bible could show. Either way, the test can only find a link if the book's use
of a verse matches one commentary and not the others.

**Their way first.** The reader set the book beside Henry and Clarke. Two commentaries can't show
that those two stand out, so they go in a group: every commentary on the New Testament the library
holds with readable notes on Luke 12. That is thirteen: Henry, Clarke, Poole, Burkitt, Baxter,
Hammond, Pitman, Macknight, Brown, Scott, Wesley, Guyse and Doddridge.

**What I did.** First, find where the book reuses Luke 12: a run of words, or a rare pair, that the
book shares with a Luke 12 verse and with no other chapter of the Bible. That gives 12 passages at
8 verses. Some are real borrowings (12:19 "eat, drink, and be merry", 12:48 "few stripes"). Some
are chance: "people insomuch that they" is just how the book talks. Chance matches count the same
for every commentary, so they can't favour one.

Then, for each passage and each commentary, an AI model read the commentary's note on the verse and
the book's passage, and answered one question (simulated judging): does the book use the verse in
the sense this note gives it? The rule, set in advance: Henry or Clarke is the answer only if its
rate of yes is the highest, at least 20 points above the middle commentary, over at least 10
verses. As a decoy, *The Late War* (1816), which has one Luke 12 phrase ("many stripes"), went
through the same questions.

**The check.** Before its answers count, the judge has to show it can tell two commentaries apart.
A second model read two commentaries' notes on the same verse. Where the notes read the verse
differently, it wrote a made-up passage that follows one and not the other. The judge then had to
say yes for the note followed and no for the other, on at least 85 percent of 40 such pairs.

**Why the check failed, and what that shows.** The writer was given 80 pairs of notes. It judged 68
of them to say the same thing, and found only 12 that differ. On Luke 12 the commentaries of 1650
to 1830 mostly agree with each other. So the check had 12 items, not 40. On those 12, the judge said
yes for the note followed every time, but it also said yes for the *other* note 7 times. Two notes
that both call the rich man's "eat, drink, and be merry" the folly of worldly security read alike to
it.

So this judge can't tell one commentary from another on Luke 12, and the rule ("Henry or Clarke
stands above the rest") can't be scored. More verses would not change that, so the run was not
extended. The failure runs one way only: the judge says yes too easily, not no too easily. Every
"followed" item got its yes.

<!-- fig:bom131_judge -->

**What came back anyway.** The real questions were asked before the check was scored, so their
answers are reported, without a verdict. Two yeses in 126 questions, from a judge that leans
toward yes. Both are at 12:19, where Poole and Scott read "eat, drink, and be merry" as sinful
mirth in false security; with much the same note from Henry and Clarke, the judge said no. That is
the check's weakness showing in the real run. Henry: 0 of 12. Clarke: 0 of 12.

The verse that matters most is clear-cut, and it needs no fine judging. At 12:47-48, "few stripes",
the judge could read ten of the twelve notes asked; Henry's and Scott's ran past the part it was
shown. All ten read the verse the same way: punishment in proportion to what the servant knew.
Henry's note, read whole in the library's 1828 printing, says the same in so many words: "his ignorance excuses in part, but not in whole." Clarke's: those who had
little light "shall have few stripes, shall be punished only for the abuse of the knowledge they
possessed." The book uses the words for something else: a false teaching that God will beat the
guilty with a few stripes and save them at last. Not one commentary reads the verse that way.

Clarke's note does say one more thing. "The subject of the 47th and 48th verses has been greatly
misunderstood, and has been used in a very dangerous manner. Many have thought that their ignorance
of divine things would be a sufficient excuse for their crimes; and that they might have but few
stripes, they voluntarily continued in ignorance." So a misuse of "few stripes" as an excuse for
sin was known to a commentator of the 1810s (the library's copy is dated 1817). It is not the
book's misuse. Clarke's people hope ignorance will lighten the sentence; the book's people expect
God to wink at known sin and save them anyway. But it shows the verse was being bent in that
direction in the period.

**What it means, and what it doesn't.** There is no sign that the chapter reads Luke 12 the way
Henry or Clarke did, or any of the thirteen. Where it borrows Luke 12, it uses the words in a sense
none of them gives. On "few stripes" the commentaries agree with one another and the book departs
from all of them. A judge that can't separate close commentaries can't show that Henry is closer
than Poole. It can show that the book is close to none of them.[[ref:data/lab/reruns/luke12_commentaries/result.json]][[ref:data/lab/reruns/luke12_commentaries/located.json]]

For the two readings, this removes the commentaries as a source for the chapter's *reading* of
Luke 12. It does not say where the chapter's sense came from. The book presents "few stripes, and
at last saved" as the false teaching of its opponents, and that sounds like the Universalism debate,
which both readings expect the chapter to address. Whether print of the time used the phrase in the
book's sense is the next test (BOM-129).

One limit stays with this design: a judge that could separate commentaries that mostly agree would
need pairs of notes that clearly disagree, and on Luke 12 there are few.

### Would a real ancient text have zero anachronisms? (BOM-134)

*This is the first of three steps. This one asks whether real ancient texts have anachronisms,
and how many. BOM-136 adds more ancient texts and books that claim to be older than they are.
BOM-137 asks how each anachronism is used: a thing the people have, or a word in a vision.*

**The claim.** Since 1830 critics have listed things in the Book of Mormon that seem out of place
in ancient America: horses, steel, wheat, silk, chariots, coins. A common form of the argument
says that a real ancient record would have none, so a book with dozens must be modern. Defenders
answer item by item. Some items have since been found, they say; others are translation words,
like "horse" used for a native animal. Matthew Roper's 2025 tally (BOM-113) lists 227 items and
counts most as confirmed.

Both sides argue about one book. Neither has asked what an ancient text known to be genuine
looks like when it is read the same way. And genuine texts do have anachronisms. Genesis gives
Abraham camels, centuries before camels were kept in that land. The King James Bible says "steel"
where the Hebrew means bronze. So the question is not "zero or not". It is "how many, compared
with what?"

**What each reading expects.** If the book is a modern composition, its things come from the
Bible and from the writer's own world. Read against an ancient American setting, it should look
like the known fakes. If the book is an ancient record translated, the prediction depends on how
the translation worked:

- In a *tight* translation, the English closely follows an original. The things in it should
  fit the setting about as well as the things in other genuine texts fit theirs.
- In a *loose* translation, Joseph Smith put the meaning into his own words. Then his own world's
  words could come through, even from a genuine original. This predicts a high count too, the same
  as a modern composition. This test cannot tell those two apart.
- In the *translation-word* reading, some English words stand for different original things:
  "horse" for a deer or tapir, "sword" for a wooden club edged with obsidian. Then a count of
  anachronisms in the English overstates the original.

**Their way first.** The lists on both sides look at the book alone. Roper counts confirmations
for the book's items only, and so does every critic's list. No one has read a genuine ancient
text the same way and counted what turns up.

**What I did.** I read twelve texts the same way. Seven are genuine ancient texts, mostly in the
English of 1611 to 1820: the King James histories (Genesis to Kings), Whiston's Josephus
(*Antiquities*, books 1 to 11), Pope's *Iliad* and *Odyssey*, Beloe's Herodotus (1791), Sale's
Koran (1734), and the native Mesoamerican texts used in BOM-111. Old English translations are the
fair comparison, because the book is itself an English text of that age that presents itself as a
translation. Three are fakes presented as ancient: Macpherson's *Ossian* (1760s), O'Connor's
*Chronicles of Eri* (1822) and Solomon Spalding's manuscript (about 1812). One is a novel set in
its own time, *The Late War* (1816), which should have almost nothing to find. The twelfth is the
1830 Book of Mormon.

From each text I drew 140 passages of 300 words by a fixed random seed. An AI model listed the
concrete things in each passage. Then, for each thing, it said whether that thing is attested in
the text's own claimed place and time: Abraham's Canaan for Genesis 12, Troy about 1200 BC for the
*Iliad*. For the book, the setting is Mesoamerica from about 600 BC to AD 421, as in BOM-113.
This is simulated judging by an AI model throughout.

An anachronism comes in two kinds. Either the thing itself is in the story, or the English is a
translator's word for an original word that meant something correct for the period, like the King
James "steel" for bronze. The second kind needs an original you can check. Where there is none
(the book, *Ossian*, *Eri*, Spalding), every anachronism counts as in the story. I report both
kinds and the total, per 10,000 words so that long and short texts compare.

**The check.** Before any real text was scored, the model had to pass four known answers:

- find planted anachronisms (gunpowder, a printed book, a clock, a pistol) dropped into genuine
  passages: at least 36 of 40;
- catch the textbook cases scholars already agree on, at least 6 of 7: camels with Abraham
  (domesticated camels reach the land around the tenth century BC); Philistines with Abraham and
  Isaac (they settle the coast around the twelfth century BC); Ur "of the Chaldees" (the Chaldeans
  appear centuries after Abraham); the town of Dan in Genesis 14 (it gets that name only in
  Judges 18); the King James "steel"; "Easter" in Acts 12 (the Greek is Passover); and iron
  among Homer's Bronze Age heroes;
- a second model (Opus) agrees on at least 100 item codes, with kappa at least 0.6;
- BOM-113's twelve reader questions still come out right.

The planted check first found 29 of 40. Nine of the eleven misses were plants that had landed in
footnotes or editors' notes. Beloe's Herodotus and Sale's Koran print their notes inside the text,
and the model said, rightly, that those passages were not the ancient text. The main count never
scores such passages, so the check was testing something the count does not do. The other two
misses were in the Mesoamerican texts, whose setting runs into the Spanish conquest, when pistols
and clocks did exist there. So the check was set to count only plants in the text's own words,
outside the Mesoamerican texts, and 32 more plants were drawn to fill the places. The bar stayed
the same. On that, it found 37 of 40 (all three misses in Herodotus). The textbook cases came out
7 of 7, agreement kappa 0.61 on 102 items, and the reader questions 12 of 12.

**The result.**[[ref:data/lab/setting/ancient_anachronisms/result.json]]

| Text | Kind | Passages scored | In the story, per 10,000 words | Translation words | All | 95% range (all) |
| --- | --- | --- | --- | --- | --- | --- |
| Koran (Sale) | genuine | 91 | 0.0 | 0.7 | 0.7 | 0.0-1.8 |
| Herodotus (Beloe) | genuine | 97 | 0.7 | 1.0 | 1.7 | 0.3-3.4 |
| Mesoamerican native texts | genuine | 94 | 1.8 | 2.5 | 4.3 | 1.8-7.1 |
| King James histories | genuine | 140 | 4.0 | 5.7 | 9.8 | 5.7-14.8 |
| Josephus (Whiston) | genuine | 121 | 9.4 | 2.5 | 11.9 | 8.0-16.0 |
| *Odyssey* (Pope) | genuine | 140 | 1.7 | 13.6 | 15.2 | 11.4-19.1 |
| *Iliad* (Pope) | genuine | 140 | 2.4 | 19.8 | 22.1 | 17.9-26.9 |
| *The Late War* (own time) | 1816 | 135 | 3.2 | – | 3.2 | 1.5-5.4 |
| *Ossian* | fake | 136 | 34.6 | – | 34.6 | 26.5-44.1 |
| **Book of Mormon** | | **140** | **52.1** | **–** | **52.1** | **43.6-61.0** |
| *Chronicles of Eri* | fake | 134 | 124.1 | – | 124.1 | 103.5-145.0 |
| Spalding's manuscript | fake | 135 | 135.6 | – | 135.6 | 119.8-151.9 |

Passages that are notes or front matter are not scored. That is why the Koran has 91 passages and
Herodotus 97.

<!-- fig:bom134_rates -->

Three things come out of it.

First, genuine ancient texts are not at zero. Every one has some: 0.7 to 22 per 10,000 words.
Most of the high counts are translators' words: Pope's "steel" and "brass" for Homer's bronze,
the King James "brass". Counting only things in the story, the genuine texts run from 0 to 9.4.
Josephus is highest. The King James histories are at 4, mostly the textbook cases: camels with
Abraham, Philistines, place names before their time. *The Late War*, which has no reason to
contain any, still scores 3.2. That is roughly the coder's level of false alarms.

Second, the measure works. All three fakes come out above all seven genuine texts, on both
counts. The test tells a known fake from a genuine ancient text read in old English.

Third, the book is at 52 per 10,000 words, all of it counted in the story by the rule. That is
above every genuine text: 2.4 times the highest total (the *Iliad*) and 5.6 times the highest
in-story count (Josephus). It sits among the fakes, between *Ossian* (35; the ranges just touch)
and *Eri* and Spalding (124 and 136).

The book's 219 items are a mix. Some are swords (15), silver (6), plates (5), flocks and herds
(11), wine and vineyards (10). Many are religious and Israelite words judged against
Mesoamerica: church, Zion, the house of Israel, Gentiles, scriptures. Some are in prophecy or
quotation, and some are names (Zarahemla). The coder counts unattested names in every text the
same way: Heshbon and Edom in Genesis, Selma and Lochlin in *Ossian*. This count does not yet ask
how each item is used. BOM-137 does.

**Is there one item that settles it, like the horses?** The debate keeps returning to a handful of
items. For each, the table gives: whose it is in the book (BOM-109's reading of every mention:
the book's own people, a figure of speech or quotation, or a prophecy); its standing in Roper's
tally, with BOM-113's code; what this test coded in the book's 140 passages; and what turned up of
the same kind in the genuine texts.

| Item | In the book, whose (BOM-109, readings) | Roper's status (BOM-113's code) | This test, book's sample | Same kind in the genuine texts |
| --- | --- | --- | --- | --- |
| Horses | the book's people 11, figure 2, prophecy 1 of 14; "have" 13 | 3 confirmed, 1 partial ("in Book of Mormon times"); BOM-113: all four "the Americas, another time or place" (the Ice Age horses) | 1 anachronism | none in the sample; the nearest kind is camels with Abraham (below) |
| Asses and camels | people 2, figure 4 of 6 | 2 partial, 1 unconfirmed; Old World only | none sampled | **camels: King James histories 3, Josephus 1**, all in the story |
| Cattle | people 7, prophecy 3, figure 5 of 15 | 5 confirmed; Old World only | 1 | none |
| Sheep and goats | figure (a "flock" of people) 12, people 3 of 15 | 3 confirmed; mostly Old World only | 6 ("flocks") | none |
| Swine | people 1, figure 1 of 2 | 1 confirmed; Old World only | none sampled | none |
| Wheat and barley | people 5 of 6 | wheat unconfirmed; barley confirmed (BOM-113: in the Americas, another time or place) | 2 | none |
| Vine, olive, fig | figure or quotation 15 of 15 (the olive-tree allegory, Isaiah) | grapes, wine confirmed; Old World only | 12 (wine 6, vineyard 4, olive 2) | none |
| Silk and linen | people 10, prophecy 4, figure 1 of 15 | both confirmed; Old World only | 3 | none |
| Iron and steel | people 5, figure 9, others 1 of 15 | 5 confirmed, 1 partial, 3 unconfirmed (steel in the New World, steel swords there, iron smelting); mostly Old World only | 2 anachronisms, 1 attested, 1 can't tell | **translation words: Pope's *Iliad* 18 ("steel" 14), *Odyssey* 5, the King James "bow of steel"** |
| Brass and bronze | the book's people 15 of 15; have 13, brought 2 | 2 confirmed (Old World only), copper partial | 3 | **translation words: King James "brass" 9, *Iliad* 11, *Odyssey* 7, Josephus 3** |
| Chariots | people 5, figure 2, prophecy 1 of 8 | partial; Old World only | none sampled | none |
| Elephants | people 2 of 2 | 2 confirmed, 1 partial; BOM-113: the Americas, another time (mammoths) | none sampled | none |
| Coins and money | (not a BOM-109 feature) | metal money confirmed, gold money partial, silver money unconfirmed, money names partial | 1 ("money") | King James "money" 2, translation word |

Genuine ancient texts have the same kinds of thing. **The camels in Genesis are the genuine case
nearest the horses.** An animal is in the story, owned and used by the people, before the animal
was there, and this test catches it the same way. The metals have neighbours too, but of the other
kind. Homer's "steel" and the King James "brass" are a translator's word for a known original that
meant bronze. That defence needs the original. For the book there is none to check, so by this
test's rule its brass and steel count in the story, as *Ossian*'s harps do.

No single item settles it. Genesis carries the camels and is still at 4 per 10,000 in the story.
What separates the book from the genuine texts is not any one item but the rate. The horses
matter less here than the debate makes them seem. In the book they belong to the people (11 of
14 readings), so they are hard to read as a figure of speech. But they are one coded item in 140
passages. The vineyard and the flocks, mostly figures of speech in BOM-109's reading, add more to
the count than the horses do.

**What it means, and what it doesn't.** The claim as usually put, "if ancient, zero", is wrong. No
genuine ancient text read this way has zero, and the *Iliad* has 22 per 10,000 words. A fairer form
of it holds on this measure. Read the same way, the book carries anachronisms at more than twice
the rate of any genuine text here, and at five times the highest in-story rate. It falls among the
known fakes.

For the readings:

- A *tight* translation of an ancient record would be expected among the genuine texts. The book
  is not among them on this count.
- The *translation-word* reading cannot be tested here, because there is no original to check. What
  the count does show is the scale it would need. Even counting every translator's word as an
  anachronism, no genuine text reaches half the book's rate.
- A *loose* translation and a modern composition both predict a high count. This result does not
  separate them.

What it measures is how well the book's things fit Mesoamerica from 600 BC to AD 421, as this coder
judges them, against how well other texts' things fit their own settings. It does not say who wrote
the book or when. Archaeology may still find things that are not known now. The same is true for
every text here, and each is judged against what is known today.

The limits of the evidence:

- Every count is one model's coding (simulated judging). A second model agreed at kappa 0.61 on
  the check items. That is moderate.
- The setting is BOM-113's: Mesoamerica. A reader who places the book elsewhere in the Americas
  would set the questions differently. Items attested nowhere in the pre-Columbian Americas, such as
  wheat, cattle and swine, would not change.
- The coder does not tell a figure of speech or a prophecy from a thing in the story. The vineyard
  of an allegory counts like a vineyard. That is true for every text, but it need not affect every
  text equally.
- The translation-word kind cannot be given to any text without an extant original. That is why
  the fakes and the book show none. *Ossian* also claimed to be a translation.

**Next.** Two things, and the next two sections take them up. Seven genuine texts and three
modern fakes leave out the closest comparison: books that are truly ancient but claim to be older
than they are. BOM-136 adds them, with twelve more genuine texts from Babylon to China. And the
count treats every mention alike, a sword in a battle and a sword in a prophecy. BOM-137 sorts each
item by how it is used.

### "A few stripes": a new sense, but whose? (BOM-129)

**The setting.** In the 1820s one of the loudest religious arguments in New England and New York
was over Universalism: the teaching that God will in the end save everyone. Some Universalists
held that the wicked are punished for a time after death and then saved. Others, led by the Boston
preacher Hosea Ballou, came to deny any punishment after death. Their opponents answered that such
a doctrine let people sin without fear. 2 Nephi 28 reads like a reply. Nephi foretells people who
will say "eat, drink, and be merry; nevertheless, fear God, he will justify in committing a little
sin", and "if it so be that we are guilty, God will beat us with a few stripes, and at last we
shall be saved in the Kingdom of God" (verses 7 and 8, in the 1830 wording).

**The claim.** A reader of the first paper (2026) pointed out that the chapter takes New Testament
words and gives them a meaning their verse doesn't have. In Luke 12:47-48 "few stripes" is for the
servant who didn't know his master's will: punishment in proportion to what you knew. In the book
it is a false teaching: God will punish lightly and save everyone in the end. The reader said that
new sense is the Universalism debate of the 1820s, so the new sense dates the book.

**What the claim would mean.** A new sense can date a text if the sense itself has a date. If print
of 1780 to 1829 used "few stripes" to mean "light punishment, then salvation" and print before 1780
did not, a text using it that way belongs with the later print. If the sense was already in print
in the 1600s, or was never in print at all, it dates nothing.

**What each reading expects.** Readers who take the book as written in the 1820s would expect its
new senses to be the senses of the 1820s, taken ready-made from the debate around it. For believing
readers the chapter is a prophecy of the last days, which could describe the errors of the 1820s
too. What separates the readings is not the topic, which both expect, but the source of the
senses. Senses that match the period's print would point to a writer drawing on that print.
Senses found in no print of either period don't point anywhere: they fit a prophecy in its own
terms, and fit as well a writer bending Bible phrases to his own ends.

**Their way first.** The reader showed the examples, and they are real. The test before this one
(BOM-131) found that none of thirteen Bible commentaries reads "few stripes" the book's way. What
had not been counted is whether print *of the period* used these phrases in the book's sense more
than print before it did.

**What I did.** Three steps, each answered by an AI model (simulated judging):

1. Take the New Testament phrases that turn up in the book's chapters set before Christ (from
   BOM-124, filtered as in BOM-128, so that everyday English like "in the morning" is out). For
   each, the model reads the King James verse and the book's passage and says whether the book uses
   the phrase in the SAME sense or a NEW one; for a new one it writes the sense in one line. 908
   phrases asked.
2. For up to 40 phrases answered NEW, draw 20 library books from 1640-1779 and 20 from 1780-1829
   that use the phrase word for word, one use per book. The model reads each use: does it carry the
   book's new sense? "A few stripes" and "eat, drink, and be merry" are always in.
3. For phrases about punishment after death, the model also says which side the passage takes:
   endless punishment (FOR), punishment that ends or everyone saved (AGAINST), or neither.

The verdict, per source: for each phrase, the share of yes in 1780-1829 minus the share in
1640-1779, averaged over the phrases. "1820s sense" needs the average at least 15 points up, with
its 95 percent range above zero. "Older sense" is within 5 points of zero, or down.

Two decoys went through the same steps. *The Late War* (1816), a book of the period written in imitation
Bible English, shows what a book of the 1810s looks like on this measure. Twenty sermons printed in
the 1650s must not come out "1820s sense": a sense in print in 1655 can't be an 1820s invention.

**The check.** 60 made-up items with known answers: 20 verses set against themselves (must be
SAME), 20 passages using a verse's phrase in a plainly other sense (must be NEW), and 20
period-style uses with a stated sense (yes or no). At least 90 percent right on each, and a second
model agreeing with the first on 100 real step-1 items, with kappa (agreement beyond chance) at
least 0.6. It passed: SAME 20 of 20, NEW 18 of 20, uses 19 of 20, kappa 0.64.

**The result.** In step 1 the model called 346 of the book's 908 phrases a new sense (38 percent),
46 of *The Late War*'s 108 (43 percent), and 216 of the 1650s sermons' 908 (24 percent). Then step
2:[[ref:data/lab/reruns/new_senses/result.json]][[ref:data/lab/reruns/new_senses/phrases.json]]

| Source | Phrases | Yes share, 1640-1779 | Yes share, 1780-1829 | Late minus early (95% range) | Verdict |
| --- | --- | --- | --- | --- | --- |
| Book of Mormon | 39 | 6.4% | 5.1% | -2.1 points (-4.7 to +0.3) | older sense |
| *The Late War* (decoy) | 40 | 5.1% | 5.4% | +0.3 points (-1.9 to +2.5) | older sense |
| 1650s sermons (decoy) | 40 | 7.9% | 3.7% | -4.2 points (-7.5 to -1.3) | older sense |

The shares are over the 40 phrases read for each source; the verdict leaves out the phrases step 1
called SAME, which for the book is "eat, drink, and be merry".

<!-- fig:bom129_eras -->

Two things stand out. First, the book's new senses are rare in print in *either* period. About one
use in sixteen to twenty carries the book's sense, before 1780 or after, and 21 of its 40 phrases
got no yes at all. Where the book bends a New Testament phrase, it mostly bends it its own way.

Second, there is no move toward the 1820s. If anything the shares go down slightly, as they do for
the 1650s sermons. That decoy shows the test can see a lean: the sermons' own senses are more
common in the earlier period, which holds their decade. The book shows no lean toward the 1820s.

**The two phrases the reader named.**

*A few stripes.* Not one of the 40 library uses carries the book's sense, in either period. They
quote Luke for what Luke says: degrees of punishment. On the side question, 8 of the 20 early uses
and 6 of the 20 late ones use the verse to argue for endless punishment, 2 late ones argue against
it, and the rest take no side. Even those two do not use it the book's way. One sets out the view
that the wicked are finally destroyed; the other is by a universalist who expects all to be saved.
Both read "few stripes" as graded, deserved punishment, as Luke does, not as an excuse for sin. So
the phrase was in the debate over punishment, but in print it was used to say that punishment is
fair and graded. The book's version, light punishment for known sin and then salvation, is how the
book's speakers put it, and no use in the library puts it that way.

*Eat, drink, and be merry.* Here step 1 said SAME: the book uses it as Luke does, for living at ease. So it is not in the verdict. Read anyway, the book's sense turns up in 6 of
20 early uses and 12 of 20 late ones. That rise of 30 points rests on one phrase and 20 uses a
period, and the sense is close to Luke's own; it suggests the saying was more common in that sense
later, and settles nothing on its own. It matches BOM-128: the pairing with "for to-morrow we die"
is in print from 1695, mostly from 1790 on.

**What it means, and what it doesn't.** On this measure the book's new senses do not date it to the
1820s. They are not the period's usage, and they are not the earlier period's either: most appear
in neither period's print. That fits a writer bending Bible phrases to his own ends; it does not fit
one taking ready-made senses from the debate of the day.

For the two readings, this removes one specific argument for an 1820s date: the phrases were not
carried over in the debate's senses. It does not remove the chapter's subject. BOM-130 found that
writing from the Universalism debate sits nearer this chapter than an unrelated one, which both
readings expect. A prophecy of the last days and an 1820s writer answering his neighbours would
both describe the doctrine in their own words, and this test cannot tell those apart.

The limits:

- Every reading is one model's (simulated). The check passed, but the line between SAME and NEW
  has only moderate agreement between two models (kappa 0.64), and a phrase can be called NEW for
  a small shift.
- The "book's sense" in step 2 is the one line step 1 wrote. A narrow line ("everyone is saved in
  the end") gets few yeses anywhere. That keeps the shares low for every source alike, but it means
  the test asks for the book's exact sense, not a family likeness.
- Twenty uses a period is few for any one phrase. The verdict rests on the average over about 40.
- The library is what HathiTrust, Harvard and the Text Creation Partnership hold. It is heavier on
  sermons and theology in the earlier period.

### More ancient texts, and books that claim to be older than they are (BOM-136)

*The second of three steps. BOM-134 found that genuine ancient texts do have anachronisms, but
few, and that the Book of Mormon has many more, about as many as known fakes. This step widens
the comparison. BOM-137 then asks how each anachronism is used.*

**Why a second step.** BOM-134 read every text the same way. An AI model listed the concrete
things in 300-word passages and judged each one against the place and time the text claims. Seven
genuine ancient texts, mostly Greek and Hebrew in old English translations, came out at 0.7 to 22
anachronisms per 10,000 words. Three modern fakes came out at 35 to 136. The book came out at 52.

That leaves two questions, and both matter for what a high score means.

First, were the seven genuine texts typical? Texts from Babylon, Egypt, India or China might
behave differently.

Second, the fakes were all modern. So a high score might mean "written in modern times", or it
might mean only "not written in the time and place it claims". There is a group of texts that
separates those two: the *pseudepigrapha*. These are truly ancient books that claim to be older
than they are, or to be by someone who did not write them. *1 Enoch* claims to be by Enoch,
before the Flood. Scholars date it to the last centuries BC. If such books also score high when
read against the setting they claim, then a high score cannot by itself date a text to modern
times.

**What each reading expects.** Neither main reading of the Book of Mormon expects it to behave
like a pseudepigraphon, so this step is mostly a test of the instrument. (Some believers read the
book as inspired scripture written in the 19th century in ancient dress. On this measure that view
predicts the same as a modern composition.) If the book is an ancient record
translated tightly, it should sit with the genuine texts, however many are added. If it is a
modern composition, it should sit with the fakes. The pseudepigrapha decide what "sitting with
the fakes" can be taken to mean.

**What I did.** The same method as BOM-134, unchanged: 300-word passages, up to 140 a text, drawn
by the same seed, the same questions (simulated judging by an AI model). Eighteen more texts:

- **12 genuine**, each read against its own setting: the *Seven Tablets of Creation* and
  *Gilgamish* (Babylonia), Hammurabi's laws, Budge's *Book of the Dead* and *Legends of the Gods*
  (Egypt), the *Didache*, the *Biblical Antiquities* (a retelling of Bible history from the first
  or second century AD), Elton's Hesiod (1815), Jones's *Sacontala* (1792) and Wilkins's *Bhagvat-Geeta*
  (1785) from India, Legge's Chinese classics, and Rodwell's Koran (1861).
- **6 pseudepigrapha**, each read against the setting it *claims*, as the book is: *Enoch* twice
  (Laurence's 1821 translation and Charles's of 1917), *Jubilees* (it claims to be told to Moses at
  Sinai; written in the second century BC), the *Testaments of the Twelve Patriarchs* (1791
  English), Hone's *Apocryphal New Testament* (1820), and *Pistis Sophia* (it claims to record
  Jesus teaching after the resurrection; written in Egypt in the third or fourth century AD).

The Koran and *Enoch* each come in two translations. That shows how much the translator alone
moves a count.

Some of these books carry long modern material that is not the ancient text: Budge's essays,
Plutarch's appendix to the *Legends*, the encyclopedia essay printed with Hammurabi, the
translator's own "Testament of Jacob" at the end of the *Twelve Patriarchs*, de Sacy's Latin
extracts after Laurence's *Enoch*. Those were taken out before reading. Budge's *Egyptian Heaven
and Hell* was left out entirely, because it is mostly Budge describing the texts in his own words.

Two books mix editor and ancient text too closely for that. Elton prints long notes among Hesiod's
verses, and Hone introduces each book with his own preface. A passage that mixes verse and note was
read as Hesiod's own words, so some of Elton's notes counted as Hesiod: Babylonia, the tower of
Bel, Humboldt's Mexican temples. Cutting by passage cannot separate them. They have to be separated
item by item, which BOM-137 does. Here the scored numbers stand, marked with an asterisk.

**The check.** Twenty planted anachronisms (gunpowder, a printed book, a clock, a pistol) in these
texts' own passages, at least 18 to be found. It found 19. The miss was a pistol in Hesiod that the
model never listed.

**The result.** Anachronisms per 10,000 words, with BOM-134's texts alongside:[[ref:data/lab/setting/ancient_anachronisms/result.json]][[ref:data/lab/setting/ancient_anachronisms_wave2/result.json]]

| Text | Group | In the story | All | 95% range (all) |
| --- | --- | --- | --- | --- |
| *Didache* (10 passages, the whole text) | genuine | 0.0 | 0.0 | – |
| *Sacontala* | genuine | 0.0 | 0.3 | 0.0-0.9 |
| *Legends of the Gods* | genuine | 0.0 | 0.4 | 0.0-1.2 |
| Koran, Sale / Rodwell | genuine | 0.0 / 0.3 | 0.7 / 0.8 | 0.0-1.8 / 0.0-1.8 |
| *Seven Tablets of Creation* | genuine | 0.0 | 1.2 | 0.0-3.6 |
| *Bhagvat-Geeta* | genuine | 0.0 | 1.4 | 0.0-3.8 |
| Herodotus (BOM-134) | genuine | 0.7 | 1.7 | 0.3-3.4 |
| *Book of the Dead* | genuine | 0.5 | 2.7 | 1.0-4.7 |
| Mesoamerican texts (BOM-134) | genuine | 1.8 | 4.3 | 1.8-7.1 |
| Chinese classics (Legge) | genuine | 1.9 | 4.6 | 1.9-7.9 |
| Hammurabi | genuine | 0.0 | 7.7 | 2.6-13.7 |
| *Biblical Antiquities* | genuine | 7.9 | 7.9 | 4.4-11.6 |
| *Gilgamish* | genuine | 2.6 | 9.4 | 5.2-13.5 |
| King James histories (BOM-134) | genuine | 4.0 | 9.8 | 5.7-14.8 |
| Josephus (BOM-134) | genuine | 9.4 | 11.9 | 8.0-16.0 |
| *Odyssey*, *Iliad* (BOM-134) | genuine | 1.7, 2.4 | 15.2, 22.1 | 11.4-19.1, 17.9-26.9 |
| Hesiod (Elton) | genuine | 12.8* | 17.4* | 8.2-28.2 |
| Hone's *Apocryphal New Testament* | pseudepigraphon | 6.2* | 7.7* | 3.5-12.8 |
| *Enoch* (Laurence, 1821) | pseudepigraphon | 18.8 | 21.6 | 15.0-29.1 |
| *Enoch* (Charles, 1917) | pseudepigraphon | 31.3 | 32.0 | 23.7-40.9 |
| *Jubilees* | pseudepigraphon | 32.9 | 33.6 | 26.2-41.9 |
| *Twelve Patriarchs* | pseudepigraphon | 32.6 | 33.7 | 24.6-43.5 |
| *Ossian* (BOM-134) | fake | 34.6 | 34.6 | 26.5-44.1 |
| **Book of Mormon** (BOM-134) | | **52.1** | **52.1** | **43.6-61.0** |
| *Pistis Sophia* | pseudepigraphon | 91.4 | 91.4 | 76.0-109.3 |
| *Chronicles of Eri*, Spalding (BOM-134) | fake | 124.1, 135.6 | 124.1, 135.6 | 103.5-145.0, 119.8-151.9 |

\* Includes some of the editor's notes, as described above. BOM-137 finds 16 of Hesiod's 34 items
and 2 of Hone's 31 in the notes.

<!-- fig:bom136_rates -->

Four things come out of it.

**1. Genuine ancient texts stay low, wherever they are from.** There are now 19 genuine texts,
from Babylon to China. In all, they run from 0 to 22 per 10,000 words. In the story, leaving aside
Hesiod's notes, they run from 0 to 9.4. Seven have none in the story. The *Didache* has none at all.
So for some texts, "a real ancient text would have zero" is close to true, if only the story is
counted. The highest totals are still translators' words: Pope's "steel", Thompson's "mead" and
"ruby" in *Gilgamish*, "corn" and "money" in King's Hammurabi.

**2. Books that claim to be older than they are come out high.** Read against the setting they
claim, *Enoch*, *Jubilees* and the *Twelve Patriarchs* sit at 22 to 34, level with *Ossian*. In
*Enoch*, the man before the Flood meets books and ink, swords, iron, horses and chariots.
*Jubilees* has "Ur of the Chaldees" and camels in the patriarchs' day. The *Twelve Patriarchs* has
Jacob's sons quoting "the book of Enoch" and speaking of the temple and its high priests. The
measure picks up what it should: a text not written in the setting it claims.

**3. The book is above all of them but one.** At 52, the book is above all 19 genuine texts and 5
of the 6 pseudepigrapha. Only *Pistis Sophia* is higher, at 91. Nearly all of its count is its own
picture of heaven: "the Treasury of the Light", the aeons, "the Virgin of Light", judged as if they
were things on the Mount of Olives. That is the coder treating doctrine as objects. The book's
count has some of the same, in its religious words and prophecies. BOM-137 separates them.

**4. The translator matters, sometimes.** Sale's and Rodwell's Korans, a century apart, come out
the same (0.7 and 0.8). The two *Enochs* do not: Laurence's is at 22, Charles's at 32. Their ranges
overlap (15 to 29 and 24 to 41), so part of the gap may be chance. But a text's number can move by
a third on the translation alone.

**What it means, and what it doesn't.** With 19 genuine texts, the book is still above every one,
by more than double. It sits with the books that were written later than the setting they claim,
and with the known fakes. This measure cannot tell those two apart. *Enoch* is truly ancient, just
not from before the Flood, and *Ossian* is from the 1760s. Both score high.

So a high score here does not mean "modern". It means the book's things fit the setting it claims
(Mesoamerica, 600 BC to AD 421, as BOM-113 set it) about as badly as the pseudepigrapha's things
fit theirs. For a reader who takes the book as an ancient record, that is the question to answer:
why its things fit its setting worse than any genuine text's do. The usual answers are a different
setting, translation words for native things, or a loose translation in Joseph Smith's own words.
For a reader who takes the book as written in the 1820s, the result is what that reading predicts,
but it is not proof of it. The pseudepigrapha show that a high score arises without modern
authorship.

The limits of the evidence:

- Every code is one model's (simulated judging), as in BOM-134.
- Hesiod and Hone carry some of their editors' notes in these numbers. That raises one genuine text
  and one pseudepigraphon. It does not change where the book falls.
- Doctrine and prophecy counted as things raise *Pistis Sophia*, the visionary pseudepigrapha and
  the book. They need not raise them equally.
- The *Didache* is too short for a range.

**Next.** Both of the last two points are about *how* an item is used: in a note, in a
vision, or in the story's own world. BOM-137 sorts every item on that question and counts again.

### Things the people have, or words in a vision? (BOM-137)

*The last of three steps. BOM-134 counted anachronisms in genuine ancient texts, known fakes and
the Book of Mormon, read the same way. BOM-136 added more genuine texts and the pseudepigrapha,
ancient books that claim to be older than they are. In both, the book came out above every genuine
text. This step asks whether that is because of how the count was made.*

**Why.** The first two steps counted every anachronism the same way, however the passage used it.
That is too blunt. A prophet who foresees "the Gentiles" is not describing his own world. A
vineyard in an allegory is not a vineyard anyone owns. A name such as Jerusalem tells you where
people came from, not what they had. And an editor's note printed among Hesiod's verses is not
Hesiod.

This matters most for the comparison that counts. Much of the Book of Mormon is prophecy and
quotation. Nephi sees the future of his people and of the Gentiles. Isaiah is quoted at length, from
the brass plates the book says Lehi's family brought from Jerusalem. Jacob quotes Zenos's long
allegory of the olive tree and the vineyard. The pseudepigrapha are mostly visions too. In BOM-136,
*Pistis Sophia* scored 91 almost entirely on its picture of heaven.

**What each reading expects.** If the book is an ancient record, a large share of its count
should be prophecy, quotation from Old World scripture, and names from the Old World. Take those
out, and what is left should fit the setting much better: perhaps as well as a genuine history.
If the book was written in the 1820s, prophecy and quotation would also fall away, but what the
people themselves have, use and fight with should still be out of place: drawn from the Bible and
the writer's own world. Both readings predict the count will fall. They differ on how far.

**What I did.** I did not re-read every text. I took only the items already coded as
anachronisms in the two earlier steps: 2,667 items in 1,019 passages. For each passage, an AI
model got the passage, the text's claimed setting and those items. For each item it said how the
passage uses it (simulated judging). It picks the first of these that applies:

1. an editor's or translator's **note**, introduction or heading;
2. **quoted** from another book;
3. in a **vision**, prophecy, dream or heaven, or teaching about them;
4. a **figure** of speech: metaphor, simile, parable, allegory, proverb;
5. a bare **name** of a person, people or place;
6. a **thing** the story's own people have, use, make or meet.

Then three rates, on exactly the same passages and words as before: things only; things plus
names; and everything except notes (the text's own words). Things also keep BOM-134's split: a
thing in the story, or a translator's word for a known original.

**The check.** I wrote 12 made-up passages set in Israel about 900 BC, with 48 items, 8 of each
use. A musket on the rack is a thing. "His anger is as gunpowder" is a figure. Ships of iron in a
prophet's dream are a vision. Pocket-watches in a scroll read aloud are quoted. A mother named
Washington is a name. Niebuhr's *Description of Arabia* cited at the foot of the page is a note.
The bar was 43 of 48 right, and at least 6 of 8 for every use. It got 48 of 48. A second model
(Opus) re-read 107 real items and agreed at kappa 0.875, against a bar of 0.6.

**The result.** Per 10,000 words:[[ref:data/lab/setting/anachronism_use/result.json]][[ref:data/lab/setting/ancient_anachronisms/result.json]]

| Text | Group | Things | + names | Own words |
| --- | --- | --- | --- | --- |
| *Didache*, *Sacontala* | genuine | 0.0 | 0.0 | 0.0, 0.3 |
| *Book of the Dead*, Koran (Rodwell), Herodotus, *Legends*, *Geeta*, Koran (Sale) | genuine | 0.3-0.7 | 0.3-0.7 | 0.4-2.0 |
| *Pistis Sophia* | pseudepigraphon | 1.4 | 1.9 | 91.4 |
| *Seven Tablets*, Mesoamerican texts, Legge | genuine | 1.2-3.4 | 1.2-3.4 | 1.2-4.6 |
| *The Late War* (1816) | own time | 2.7 | 2.7 | 3.2 |
| Hone's *Apocryphal New Testament* | pseudepigraphon | 3.0 | 4.2 | 7.2 |
| *Enoch* (Charles / Laurence) | pseudepigraphon | 3.7 / 3.8 | 4.4 / 4.3 | 31.5 / 21.3 |
| *Biblical Antiquities*, Josephus, King James histories | genuine | 4.4-6.4 | 6.0-10.2 | 7.9-11.3 |
| Hesiod (Elton), Hammurabi, *Gilgamish* | genuine | 7.2-7.8 | 7.7-8.7 | 7.7-9.2 |
| *Twelve Patriarchs*, *Jubilees* | pseudepigraphon | 9.5, 10.7 | 13.7, 25.5 | 33.7, 33.6 |
| *Odyssey*, *Iliad* (Pope) | genuine | 11.0, 15.7 | 12.6, 18.3 | 15.2, 22.1 |
| *Ossian* | fake | 19.9 | 23.8 | 31.6 |
| **Book of Mormon** | | **29.1** (22.4-36.0) | **34.1** | **52.1** |
| *Chronicles of Eri*, Spalding | fake | 70.4, 111.6 | 118.7, 123.0 | 122.4, 133.3 |

<!-- fig:bom137_rates -->

Things also split, as in BOM-134, into things in the story and translators' words:

- **Genuine texts, things in the story:** 0 to 4.4 per 10,000 words. Pope's Homer is high only on
  his English. The *Iliad* has 14.3 in translators' words and 1.4 in the story.
- **Pseudepigrapha, things in the story:** 1.4 to 10.0.
- **The book:** 29.1. All of it counts in the story, because with no original to check, the rule
  gives no item the translator's-word kind. None of the book's items was a note.

<!-- fig:bom137_uses -->

Five things come out of it.

**1. The pseudepigrapha fall a long way. The book falls by less.** *Enoch* goes from 22 and 32 to
under 4. Its horses, chariots, iron and swords are in Enoch's visions, not in his house. *Pistis
Sophia* goes from 91 to 1.4: 370 of its 384 items are in heaven ("the Treasury of the Light", the
aeons). *Jubilees* keeps the most, 10.7: camels, frankincense, Levites, and the feasts of weeks
and tabernacles kept in the patriarchs' own day. The book goes from 52 to 29. Of its 219 items, 44
are in visions or prophecy (the Gentiles, the Messiah, Zion), 24 are quoted (Zenos's vineyard,
Isaiah's wine and sackcloth), 21 are names (Jerusalem, the house of Israel, Zarahemla), 8 are
figures of speech (the hen and her chickens, the anchor), and 122 are things the people have.

**2. On things alone, the book moves further from the pseudepigrapha, not closer.** Counting
everything, the book (52) was about one and a half times the highest of *Enoch*, *Jubilees* and the
*Twelve Patriarchs* (22 to 34). Counting things the people have, it is 29 against their 1.4 to
10.7: nearly three times the highest. *Ossian* (19.9) is now below it too. Only *Eri* and Spalding
are higher. On this rate the book is above all 19 genuine texts, all 6 pseudepigrapha and 1 of the
3 fakes.

**3. Form matters, and it cuts both ways.** A text that is mostly visions escapes this count, and
the pseudepigrapha are mostly visions. The book is mostly history. So the fairest comparison is with
genuine histories: the King James histories (6.4), Josephus (6.3), the *Biblical Antiquities* (4.4).
The book is four to seven times those. What makes up its count is ordinary narrative: swords (13),
judges and chief judges (12), churches (12), flocks and herds (10), synagogues (5), and plates,
silver and scriptures (5 each). The horses are there, once.

**4. The editors' notes are now out.** In BOM-136, Hesiod and Hone were counted with some of
their editors' notes. Here 16 of Hesiod's items and 2 of Hone's are notes, and drop out. That
leaves Hesiod at 7.2 for things (3.1 in the story, 4.1 translators' words) and Hone at 3.0 (1.7 in
the story). Neither changes where the book falls.

**5. The things are in Mormon's history, not in Nephi's small plates.** The book is not one kind
of writing. The small plates (1 Nephi to Words of Mormon) are mostly Nephi's visions and Isaiah.
Mormon's abridgment (Mosiah to Mormon) is a long history of wars, judges and churches. Ether is
Moroni's short version of an older people's history. So I split the book's 140 passages by part,
each passage going to the part that holds most of its words, and counted again on the same
answers and the same words. Per 10,000 words, with the 95% range from resampling the passages:[[ref:data/lab/setting/anachronism_use/parts.json]]

| Part | Passages | Things | + names | Own words |
| --- | --- | --- | --- | --- |
| Small plates | 36 | 9.3 (2.8-17.6) | 14.8 (7.4-24.1) | 58.3 (39.8-78.7) |
| Mormon's abridgment | 97 | 34.4 (26.8-43.6) | 39.2 (30.9-49.1) | 48.8 (39.2-59.1) |
| Ether | 7 | 57.1 (14.3-104.8) | 61.9 (23.8-104.8) | 66.7 (33.3-104.8) |
| Moroni | 0 | | | |

Counting everything, the small plates are as high as the rest. But most of what they have is
prophecy and quotation, and on things alone they fall to 9.3: plates, brass, steel, money and the
ball with its spindles. That is within the range of the genuine texts and the pseudepigrapha. The
abridgment stays at 34, and its range does not touch the small plates'. That is where the swords,
judges, churches, herds and synagogues are. So point 3 sharpens: the part of the book that is
written as a history has five to eight times the things of the genuine histories. Ether's seven
passages give 57, but seven are too few to say much; its range runs from 14 to 105. Moroni is
short, and none of the 140 passages fell in it.

This split does not separate the readings either. On the book's own account the small plates and
the abridgment have different writers. On any account they are different kinds of writing, and a
text of visions has fewer things to count.

**What it means, and what it doesn't.** Part of the believing reading's objection holds. The raw
count did overstate the book: 97 of its 219 items are prophecy, quotation, names or figures of
speech, and taking them out cuts its rate nearly in half. But what remains does not fit the claimed
setting the way a genuine history does. Take out notes, quotations, visions, figures and names, so
that a thing counts only when the story's own people have it in front of them. The book is still
above every genuine ancient text, at four times the nearest history. It is above every
pseudepigraphon, by nearly three times. The fake it sits nearest is still *Ossian*.

For the readings:

- A *tight* translation of an ancient history would be expected near the genuine histories, at 4
  to 6 things per 10,000 words. The book is at 29.
- The *translation-word* reading says some of these English words name other things: "sword" for a
  Mesoamerican obsidian-edged club, "horse" for a native animal. With no original, this count
  cannot check that word by word; a later section tests it as a rule instead. The count can
  give the scale. The most any genuine text here owes to
  translators' words is Pope's *Iliad*, at 14.3 things per 10,000 words, and Pope is a free
  translator. For all of the book's 29 to be translators' words, its translation would need about
  twice that.
- Some items are open to dispute as anachronisms at all. Judges are an office many societies have.
  "Church" can mean any gathering of believers. The coder judged them against the setting as
  written, and the counts are listed so a reader can take out any they reject. The test did not
  re-judge them; it asked only how each item is used.
- A *loose* translation, in Joseph Smith's own words for real ancient things, and a composition of
  the 1820s both predict about what is seen: ordinary things of the Bible and of 19th-century
  America in the narrative. This test does not separate them.

So the three steps together say this. Genuine ancient texts, read in old English against their own
settings, have few anachronisms in the things their people have. Books that claim to be older than
they are can score high, but mostly through visions, and they fall away once those are set aside.
The Book of Mormon's count falls too, but less, and what is left is the people's own swords, flocks,
silver, judges and churches. It does not say when the book was written or by whom. It says that the
things in its story fit the setting it is usually given (Mesoamerica, 600 BC to AD 421, as BOM-113
set it) worse than the things in any ancient text here fit theirs, including the books that claim to
be older than they are.

The limits of the evidence:

- **Whether each item is really an anachronism.** This step kept the earlier coding and asked only
  how each item is used. Swords, silver and judges in Mesoamerica are exactly what the two sides
  argue about.
- **Every code is one model's** (simulated judging). The check was perfect and the second model
  agreed closely, but it is still one model's reading.
- **The setting is one choice.** A second one, the North American "heartland", was tried below; it
  makes the book's count higher, not lower.
- **The rates use the same words as before.** A visionary text is not corrected for being
  visionary. It simply has fewer things to count.

**A rule for translation words, applied to everyone.** The believing reading's main reply to all
of this is about translation. Joseph Smith, on this view, used English words for things he had no
name for: "horse" for some other animal, "sword" for the macuahuitl, the wooden club edged with
obsidian blades that Mesoamerican warriors carried. That is a fair point, and it is one every
translator relies on. The King James translators wrote "steel" where the Hebrew meant bronze; Pope
gave Homer's heroes falchions and cutlasses. So I stated one rule and applied it to every text
alike, the genuine ones, the pseudepigrapha, the fakes and the book:

> A word in a translation may stand for a native thing it resembles (for example, "horse" for
> another animal, "sword" for a macuahuitl).

Then, for every item BOM-137 counted as a thing the people have, in every text (1,312 items in 613
passages), one question: is there a well-attested thing, in the claimed setting and period, that
this word could plausibly name? If yes, the model names it, and the item stops counting. If no, it
stays. This is simulated judging again.

**What each reading expects.** If the book is a translation of an ancient American record, most of
its out-of-place things should be translators' words with a native thing behind them, and the rule
should bring it down among the genuine texts. If it was written in the 1820s, some things should be
left that no native thing could stand for, because the writer was describing his own world and the
Bible's.

**The check.** Twelve short passages I wrote for it, with 48 items: 24 that a translator could
fairly use for a real thing of the time (a "candle" in Solomon's Israel for an oil lamp, a "frigate"
at Troy for a war galley, "writing-paper" among the Maya for bark paper), and 24 that nothing then
resembled (a pocket-watch, a musket, a telegraph, a printing press). The rule's own two examples,
horses and swords, were kept out. The bar was 43 of 48. It got 47. The miss: rice at a Trojan feast,
which it let stand as boiled barley. A second model (Opus) answered 102 of the real items again and
agreed on 86 percent (kappa 0.67, against a bar of 0.6).

**The result.** Things per 10,000 words, before and after the rule:[[ref:data/lab/setting/anachronism_rules/translation_words.json]]

| Text | Group | Before | After |
| --- | --- | --- | --- |
| King James histories, Herodotus, both Korans, Hammurabi, *Seven Tablets*, *Legends*, *Geeta*, Legge, *Didache*, *Sacontala* | genuine | 0.0-7.7 | 0.0 |
| *Enoch* (Laurence) | pseudepigraphon | 3.8 | 0.0 |
| *Pistis Sophia*, Hone, *Enoch* (Charles), *Twelve Patriarchs* | pseudepigraphon | 1.4-9.5 | 0.2-0.7 |
| *Book of the Dead*, *Biblical Antiquities*, *Odyssey*, *Gilgamish*, Josephus, *Iliad*, Mesoamerican texts | genuine | 0.3-15.7 | 0.3-1.1 |
| *The Late War* (1816) | own time | 2.7 | 0.5 |
| Hesiod (Elton) | genuine | 7.2 | 2.6 |
| *Jubilees* | pseudepigraphon | 10.7 | 4.8 |
| *Ossian* | fake | 19.9 | 5.9 |
| **Book of Mormon** | | **29.1** | **9.3** (5.5-13.3) |
| *Chronicles of Eri*, Spalding | fake | 70.4, 111.6 | 45.8, 65.7 |

<!-- fig:bom137_words -->

The rule is generous, and generous to everyone. Pope's *Iliad* drops from 15.7 to 1.0: his steel is
bronze, his falchions are swords. The King James histories drop to zero, and the model even let
the King James camels stand, among the best-known anachronisms in the Bible. The book drops by two thirds, from
29 to 9. Its swords pass (13 times, as the macuahuitl), and so does its one horse, as the rule's own
examples would lead anyone to expect. Its flocks pass as turkeys, its wine as balché, a drink of
fermented honey and bark, its plates as inscribed plaques.

What is left in the book, 39 items, falls into a few kinds:

- **Metals and money:** silver (5), brass (3), steel, iron, gold, "metals".
- **Cattle:** herds (4) and cattle.
- **Christian institutions:** the church of God, the church of Christ and churches (8), the gospel,
  disciples, the cross.
- **Offices and the like:** judges, chief judges and the reign of the judges (3), lawyers,
  synagogues.
- **Single items:** barley, silk, cimeters, the interpreters, a ball, and the Lamanites once.

The judge is not perfectly consistent from passage to passage. It let "judges" stand for a native
office eight times and refused it once, and churches went both ways. So the book's 39 could reasonably be
a little higher or lower. The counts are kept so that anyone can move any item.

Even so, the order barely changes. The book is above every one of the 19 genuine texts, the highest
of which is now Hesiod at 2.6. It is above every pseudepigraphon, the highest being *Jubilees* at 4.8
(its camels, its Levites, and its feasts kept in the patriarchs' own day). It is now above *Ossian*
too. Only *Eri* and Spalding are higher, and they keep well over half their count. *Eri*'s leftovers
are schools, letters, written laws and rolls of chronicles in ancient Ireland, which nothing native
could stand for.

**What it means.** The translation-word reply accounts for most of the book's count, as it does for
everyone's. What it cannot account for is the remainder. A genuine text read under this rule keeps
at most 2.6 things per 10,000 words; the book keeps 9.3, three and a half times that. What remains is
the kind of thing that separates the two readings: precious metals worked and traded, herds of
cattle, and churches named for Christ. On the believing reading,
these are either things archaeology has not yet found, or words for things the model could not name.
On the 1820s reading, they are a writer's own world showing through. The test cannot rule out the
first. It can say that no genuine ancient text here, put through the same rule, leaves anything
like as much.

**A second setting: North America.** Everything above judged the book against Mesoamerica, the
setting most believing scholars now give it. Some believers place it instead in eastern North
America: the Mississippi and Ohio valleys and the Great Lakes, with the Hill Cumorah in New York
where the plates were found. This is often called the heartland setting. The archaeology of that
region in the same centuries, 600 BC to AD 421, is the Adena and Hopewell cultures: great earthworks
and burial mounds, hammered copper, freshwater pearls, mica, trade reaching to the Rockies and the
Gulf. How much of the book's count is the choice of Mesoamerica?

**What each reading expects.** If the count is mostly a matter of picking the wrong place, some
other place should fit better. The heartland's defenders say it does. If the things in the story
fit no place in the ancient Americas, a second setting should do no better, and may do worse.

**What I did.** I re-coded only the book. The same 140 passages, the same items the lister found in
them (1,239), and the same coding prompt as BOM-134, word for word, with one change: the setting.
Then the same use question as above, on everything now coded an anachronism, so the "things" rate
can be compared too. All of it is simulated judging by the same model.

**The check.** Four short passages I wrote for it, with sixteen items, each coded under both
settings. Four items are attested in both (deer, flint knives, squash, dugout canoes). Four are in
neither (horses, chariots, wheat, swords of steel). Four are attested only in Mesoamerica (jaguar
hides, cacao, a stone pyramid, glyphs carved on a stone monument). Four are attested only in the
heartland (copper ornaments, grizzly bear teeth, beaver, birch trees). The bar was 29 of the 32
codes right, and 7 of the 8 place-dependent items right under both settings. It got 31 and 7. The
miss: grizzly bear teeth in the heartland, coded not attested. In fact Hopewell graves hold them,
traded from the Rockies. The model kept saying so in the same reply and correcting itself, and
those replies, with two answers in them, could not be read. They were set aside and asked again,
eight times, until one came back readable, and that one kept the wrong code.

**The result.** Per 10,000 words, the same passages and words:[[ref:data/lab/setting/anachronism_rules/second_setting.json]]

| Setting | Every anachronism | Things | + names | Own words |
| --- | --- | --- | --- | --- |
| Mesoamerica (BOM-134, BOM-137) | 52.1 (44.1-60.7) | 29.1 (22.6-36.7) | 34.1 | 52.1 |
| Eastern North America | 69.3 (60.0-79.1) | 48.1 (39.3-57.1) | 54.5 | 69.3 |

The count goes up by a third, and the things the people have go up by two thirds. Against the other
texts, the heartland's 48 things per 10,000 words is three times the highest genuine text (Pope's
*Iliad*, 15.7), four and a half times the highest pseudepigraphon (*Jubilees*, 10.7), and more than
twice *Ossian* (19.9). Only *Eri* and Spalding are higher.

What moves is plain from the items. The heartland setting turns the trappings of a kingdom into
anachronisms. Kings, coded attested in Mesoamerica, are coded not attested in the heartland twenty
times. Cities and written records move the same way, and epistles, churches and towers move from
"cannot tell" to not attested. Mesoamerica had kings, cities and writing in these centuries; the
Adena and Hopewell, as far as anyone can tell, had none of them. Little moves the other way: 7 items
in all, 5 of them silver, which Hopewell graves do hold.

The model also moved many plain words, such as army, city, sea and servant, from attested to
"cannot tell" (165 items), and a few back. Is that the setting, or is it the model reading the same
passage twice? To find out, I had the same model code the same 1,239 items again, under the same
Mesoamerican setting, with the same prompt, word for word. Then the use question again on what it
now called anachronisms. A model reading, not a person's, as before.

**What each reading expects.** If the heartland change is mostly the reader's own wobble, the
repeat should move about as many items, and the rates should shift about as much. If it is the
setting, the repeat should leave the rates where they were.

**The result.** Three readings of the same 140 passages, per 10,000 words:[[ref:data/lab/setting/anachronism_rules/reread.json]]

| Reading | Setting | Every anachronism | Things | Items coded differently from the first | Agreement with the first (kappa) |
| --- | --- | --- | --- | --- | --- |
| First (BOM-134, BOM-137) | Mesoamerica | 52.1 (44.1-60.7) | 29.1 (22.4-36.0) | (itself) | (itself) |
| Repeat | Mesoamerica | 51.2 (42.9-60.0) | 30.2 (23.3-37.6) | 199 of 1,239 (16%) | 0.74 |
| Heartland | Eastern North America | 69.3 (59.5-79.5) | 48.1 (39.5-57.1) | 381 of 1,239 (31%) | 0.52 |

The model is not perfectly steady. Read twice under the same setting, it changed one item in six,
mostly between "attested" and "cannot tell" in both directions (69 one way, 58 the other). But the
changes cancel. The repeat's rates are within one point of the first's: every anachronism down
0.95, things up 1.19, and the 95% ranges of those differences (-6.4 to 4.3, and -1.7 to 4.5) sit
on zero. The heartland is another matter: it is 18.1 above the repeat in every anachronism (range
11.0 to 25.5) and 17.9 above it in things (11.7 to 24.8).[[ref:data/lab/setting/anachronism_rules/reread.json]]

Item by item, the same picture. Of the 165 items that went from attested to "cannot tell" under the
heartland, 69 is about what reading twice does by itself; the other 96 are the setting. And the
things the setting moved did not move in the repeat. "King" was coded attested in both
Mesoamerican readings 27 times, and not attested in the heartland 19 of those times. "Army" was
attested in both Mesoamerican readings 12 times and "cannot tell" in the heartland 11 of those. Records,
cities and epistles go the same way.[[ref:data/lab/setting/anachronism_rules/reread.json]] So the
heartland change is the setting, not the reader.

**What it means.** The book's count is not mostly the cost of choosing Mesoamerica. Moving it to the
setting some believers prefer makes it worse, because the book is a story of kings, cities, armies
and written records, and those fit Mesoamerica better than they fit the mounds of Ohio. That is the
argument Mesoamerican-setting scholars themselves have made against the heartland. This test
measures it and agrees. It does not test any other setting, and it does not say there is no place
that fits.

**The translation-word rule, under the heartland.** The rule above was applied under Mesoamerica.
Under the heartland, does it bring the book's things down as far? I put the same question, word for
word, to every item the heartland reading counted as a thing the people have: 202 items in 82
passages. This is simulated judging by the same model.

**What each reading expects.** If the heartland were the book's place and its things were
translators' words, the rule should bring the book down near the genuine texts, which keep at most
2.6 per 10,000 words. If the things fit no ancient American setting, it should leave more than it
left under Mesoamerica.

**The check: half met.** Four short passages I wrote for it, set in the heartland, with sixteen
items: eight a translator could fairly use for something the Adena and Hopewell had (a
"breastplate" for a hammered copper one, a "mirror" for a sheet of mica, a "fortress" for a hilltop
enclosure, a "crown" for a copper headdress), and eight that nothing then resembled (a musket, a
telegraph, a steam-boat, spectacles). The bar was 14 of 16; it got all 16. But the second model
(Opus), answering 101 of the real items again, agreed on only 73 percent of them, a kappa of 0.47
against a bar of 0.6. The two models disagree most on the hard middle: Sonnet left an item standing
where Opus found a native thing 19 times, and the other way 8 times. Set in advance: when the check
misses, the counts are reported and not interpreted. So here they are as counts.[[ref:data/lab/setting/anachronism_rules/heartland_words.json]]

| Setting | Things before the rule | Things after the rule |
| --- | --- | --- |
| Mesoamerica | 29.1 (22.1-36.0) | 9.3 (5.5-13.3) |
| Eastern North America (check missed) | 48.1 (39.1-57.4) | 26.9 (21.0-33.1) |

The heartland items the model let pass are mostly the trappings of rule: "king" 20 times, as a
Hopewell or Adena paramount chief; the plates, as hammered copper sheets; a tower, as a platform
mound. The ones it kept are mostly the written and the domestic: epistles, records and scriptures,
flocks and herds, judges and the judgement seat, and churches. Swords went both ways, five passed
and four kept.[[ref:data/lab/setting/anachronism_rules/heartland_words.json]] On the 101 items both
models read, Sonnet kept 60 and Opus 49, so a reader trusting Opus would put the heartland count
somewhat lower. Both are far above the Mesoamerican 9.3, but because the readers did not agree well
enough, that is a description of these answers, not a finding.

