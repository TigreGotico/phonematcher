# The feature table
<!-- agent-hint
covers: the feature table: its 36 segment features, 4 tone features and `apical`, weights, sources, diacritic rules and the distance formula
source: phonematcher/data/features.json, phonematcher/data/overrides.json, scripts/build_features.py
generated: no
verify: pytest --import-mode=importlib tests/test_docs.py -k features.md
see: add-a-segment.md, compare-sounds.md, api.md
-->

Each IPA segment has a vector of 36 distinctive features, then four tone features and `apical`. A value is `True` (+), `False` (−) or `None` (0, the feature does not apply). A tone pitch is a number from −1 to 1. The table is in `phonematcher/data/features.json`. The script `scripts/build_features.py` builds it from PanPhon, the Hayes (2009) feature tables as converted to CSV by Gorman, the IPA vowel chart and a file of cited changes.

## The 41 features, in order

| # | Feature | Meaning | Weight | Source |
|---|---|---|---|---|
| 0 | `syl` | syllabic: forms the nucleus of a syllable (vowels, syllabic consonants) | 1 | PanPhon |
| 1 | `son` | sonorant: air flows without a build-up of pressure (vowels, nasals, liquids, glides) | 1 | PanPhon |
| 2 | `cons` | consonantal: a major constriction in the vocal tract | 1 | PanPhon |
| 3 | `cont` | continuant: air keeps flowing through the mouth (fricatives yes, stops no) | 0.5 | PanPhon |
| 4 | `delrel` | delayed release: a stop that opens into a fricative (affricates) | 0.25 | PanPhon |
| 5 | `lat` | lateral: air flows past the sides of the tongue | 0.25 | PanPhon |
| 6 | `nas` | nasal: air flows through the nose | 0.25 | PanPhon |
| 7 | `strid` | strident: loud, high-frequency noise (sibilants) | 0.125 | PanPhon |
| 8 | `voi` | voice: the vocal folds vibrate | 0.125 | PanPhon |
| 9 | `sg` | spread glottis: aspiration and breathy voice | 0.125 | PanPhon |
| 10 | `cg` | constricted glottis: ejectives, glottal stop, creaky voice | 0.125 | PanPhon |
| 11 | `ant` | anterior: the constriction is at the alveolar ridge or in front of it | 0.25 | PanPhon |
| 12 | `cor` | coronal: made with the tip or the blade of the tongue | 0.25 | PanPhon |
| 13 | `distr` | distributed: a long constriction along the tongue (laminal, not apical) | 0.125 | PanPhon |
| 14 | `lab` | labial: made with the lips, rounded vowels included | 0.25 | PanPhon; the chart for vowels |
| 15 | `hi` | high: the tongue body is raised | 0.25 | PanPhon; the chart for vowels |
| 16 | `lo` | low: the tongue body is lowered | 0.25 | PanPhon; the chart for vowels |
| 17 | `back` | back: the tongue body is retracted | 0.25 | PanPhon; the chart for vowels |
| 18 | `round` | round: the lips are rounded | 0.25 | PanPhon; the chart for vowels |
| 19 | `tense` | tense: a consonant feature in PanPhon; 0 on the chart vowels, whose height the step features give | 0.25 | PanPhon |
| 20 | `long` | long: the length mark `ː` | 0.125 | PanPhon |
| 21 | `velaric` | velaric airstream: clicks | 0.25 | PanPhon |
| 22 | `front` | front: the tongue body is pushed forward | 0.25 | Hayes (2009) CSV and the chart for vowels |
| 23 | `tap` | tap: one fast contact, as in `ɾ` | 0.25 | Hayes (2009) CSV |
| 24 | `trill` | trill: repeated contacts, as in `r` and `ʀ` | 0.25 | Hayes (2009) CSV |
| 25 | `atr` | advanced tongue root: + for `◌̘`, − for `◌̙` and `◌ˤ`, otherwise 0 | 0.25 | the IPA chart names the marks, and Casali (2007) |
| 26–31 | `h1` … `h6` | vowel height steps: on a chart vowel, + for each row it lies below close and − for the rest; 0 on other segments | 0.125 each | the chart |
| 32 | `palatalized` | a secondary raising of the tongue body toward the palate: `◌ʲ`, `◌ᶣ` | 0.125 | the IPA chart names `◌ʲ`, and the feature is this table's |
| 33 | `velarized` | a secondary raising of the tongue body toward the velum: `◌ˠ`; 0 for `◌̴` | 0.125 | the IPA chart names `◌ˠ`, and the feature is this table's |
| 34 | `labialized` | a secondary rounding of the lips: `◌ʷ`, `◌ᶣ` | 0.125 | the IPA chart names `◌ʷ`, and the feature is this table's |
| 35 | `pharyngealized` | a secondary constriction in the upper pharynx: `◌ˤ`; 0 for `◌̴` | 0.125 | McCarthy (1994); Hermes et al. (2017) |
| 36 | `tone_is` | the segment carries a tone: `True`, or `None` with no tone | 0.25 | the tone block of phoonnx; the weight is chosen on the dev split |
| 37 | `tone_start` | the pitch at the start of the syllable, (Chao level − 3) / 2 | 0.125 | the tone block of phoonnx; the weight is chosen on the dev split |
| 38 | `tone_mid` | the pitch at the middle of the syllable, (Chao level − 3) / 2 | 0.125 | the tone block of phoonnx; the weight is chosen on the dev split |
| 39 | `tone_end` | the pitch at the end of the syllable, (Chao level − 3) / 2 | 0.125 | the tone block of phoonnx; the weight is chosen on the dev split |
| 40 | `apical` | apical: a constriction of the tongue tip; + for `◌̺`, − for `◌̻`, otherwise 0. It follows the tone features and is not in the divisor of the distance | 0.125 | the IPA chart names the marks, and the feature is this table's |

`front` and `back` together give three positions. A front vowel is [+front, −back]. A central vowel is [−front, −back]. A back vowel is [−front, +back].

## Sources

| Source | What it gives |
|---|---|
| PanPhon (Mortensen, Littell, Bharadwaj, Goyal, Dyer and Levin 2016, "PanPhon: A Resource for Mapping IPA Segments to Articulatory Feature Vectors", *Proceedings of COLING 2016*, pp. 3475–3484, MIT licence) | 6,367 segments, features 0 to 21, their weights and the rules for diacritics. Its two tone features are not used. |
| The CSV conversion by Kyle Gorman (github.com/kylebgorman/hayes2009, Apache-2.0, in `scripts/sources/`) of the feature tables of Hayes (2009, *Introductory Phonology*, Wiley-Blackwell). Gorman's `hayes2009.py` names them as tables 4.7 to 4.9, section 4.10. | `front`, `tap` and `trill` for consonants, and the value changes in "Other changes" |
| The IPA chart (International Phonetic Association; the footer reads "IPA Chart revised to 2015/2005"), whose vowel quadrilateral is in `scripts/sources/ipa-vowel-chart.csv` | the height, backness and rounding of the 28 vowel letters |
| The extIPA chart (International Clinical Phonetics and Linguistics Association; "Revised to 2015"), the Unicode Standard 18.0 code charts U0300 and U02B0, and Chang (2007) | the meaning of the marks in `◌͈ ◌͉ ◌̪ ◌̢ ◌͇ ◌̣ ◌̭ ◌̊` and `˔ ˕ ˖ ˗` |
| `phonematcher/data/overrides.json` | every other change, each with its source and reason |

The works cited on this page are in `docs/references.bib`, with their pages.

A segment that no source gives a value for gets `front` 0, `tap` −, `trill` −, `atr` 0 and the step features 0.

## Vowels

The 28 vowel letters take their values from their place on the IPA chart, not from a feature table. The chart defines what each symbol means, so it is the first authority.

| Row or column | Features |
|---|---|
| close, near-close | `hi` + |
| close-mid, mid, open-mid | `hi` −, `lo` − |
| near-open, open | `lo` + |
| front | `front` +, `back` − |
| central | `front` −, `back` − |
| back | `front` −, `back` + |
| rounded | `round` +, `lab` + |

`hi` and `lo` give only three heights. The chart prints four height labels (close, close-mid, open-mid, open) and draws `ɪ ʏ ʊ`, `ə` and `æ ɐ` between them. This table counts these seven rows and names the three between the labels near-close, mid and near-open. The step features `h1` to `h6` give all seven in order. A vowel is + on `h1` if it is below close, + on `h2` if it is below near-close, and so on. Two vowels thus differ on as many step features as there are chart rows between them, and the distance between vowels grows with every row.

| Height | Letters | `h1` … `h6` |
|---|---|---|
| close | `i y ɨ ʉ ɯ u` | − − − − − − |
| near-close | `ɪ ʏ ʊ` | + − − − − − |
| close-mid | `e ø ɘ ɵ ɤ o` | + + − − − − |
| mid | `ə` | + + + − − − |
| open-mid | `ɛ œ ɜ ɞ ʌ ɔ` | + + + + − − |
| near-open | `æ ɐ` | + + + + + − |
| open | `a ɶ ɑ ɒ` | + + + + + + |

The chart prints three column labels: front, central and back. It draws `ɪ ʏ` between the front and central columns and `ʊ` between the central and back columns. The features give three columns, so `ɪ ʏ` count as front and `ʊ` as back. Their lower height keeps them apart from `i y u`.

The chart draws `a` at the open front corner and `ɐ` in the central column, between open-mid and open. The chart states that of a pair of symbols, the one to the right is rounded, so `a`, drawn left of `ɶ`, is unrounded. The chart draws `ɐ` alone, so this table reads it as unrounded without a source. A transcription that means open central can write `ä`, `a` with the mark the chart names "Centralized".

PanPhon gives 6 of the 28 vowels `delrel` 0 and the rest `delrel` −. A vowel has no release, so all 28 take −.

## Changes to PanPhon's diacritic rules

| Mark | PanPhon | This table | Source |
|---|---|---|---|
| `◌̈` centralized | no change | `front` −, `back` − | the IPA chart names it; the reading is this table's |
| `◌̝` raised, `◌̞` lowered | no change | on a vowel, one chart row up or down; `◌̝` on an approximant gives the fricative, `◌̞` on a fricative gives the approximant | the IPA chart names them and prints `ɹ̝` and `β̞`; the vowel step is this table's |
| `◌̟` advanced, `◌̠` retracted | no change | on a vowel, one chart column front or back | the IPA chart names them; the reading is this table's |
| `◌̹` more rounded, `◌̜` less rounded | no rule | on a vowel, one step on the rounding scale −, 0, + | the IPA chart names them; the reading is this table's |
| `◌̽` mid-centralized | no rule | on a vowel, the central column and one row nearer mid | the IPA chart names it; the reading is this table's |
| `◌̥` voiceless | `voi` −, only on voiced sonorants | `voi` − on any base | the IPA chart |
| `◌̬` voiced | no rule | `voi` + on any base | the IPA chart |
| `◌ˑ` half-long | no rule | `long` 0, between short and long | the IPA chart names it; the reading is this table's |
| `◌̚` no audible release | no rule | read; no change | the IPA chart |
| `◌ʱ` breathy-voiced release | no rule | on a voiced base, `sg` +, as `◌̤`: `bʱ` equals `b̤` and `bʰ` | this table's reading; the chart lists `ʰ` and `◌̤` only |
| `◌̘` advanced tongue root | `tense` + | `atr` +, `tense` kept | the IPA chart names it, and Casali (2007) |
| `◌̙` retracted tongue root | `tense` − | `atr` −, `tense` kept | the IPA chart names it, and Casali (2007) |
| `◌ʲ` palatalized | `hi` +, `back` − | `palatalized` + | the IPA chart names it, and the feature is this table's |
| `◌ᶣ` labio-palatalized | `hi` +, `back` −, `round` + | `palatalized` +, `labialized` + | the IPA chart names `◌ʷ` and `◌ʲ`, and the combined mark and the features are this table's |
| `◌ʷ` labialized | `hi` +, `back` +, `round` + | `labialized` + | the IPA chart names it, and the feature is this table's |
| `◌ˠ` velarized | `hi` +, `back` + | `velarized` + | the IPA chart names it, and the feature is this table's |
| `◌̴` velarized or pharyngealized | `hi` +, `back` + | `velarized` 0, `pharyngealized` 0 | the IPA chart |
| `◌ˤ` pharyngealized | `lo` +, `back` + | `pharyngealized` +, `atr` − | the IPA chart names it, and McCarthy (1994), Hermes et al. (2017) and Al-Solami (2017) describe it |
| `◌˞` rhoticity | `hi` +, `round` +, `ant` − | `ant` − only | the IPA chart names it; the reading is this table's |
| `◌̩` syllabic | `syl` +, only on a continuant without delayed release or on a sonorant | the same, and on any fricative | the Unicode chart (U0250): `ɿ` is "IPA spelling - 007A z 0329" |
| `◌̃` nasalized | `nas` +, only on a voiced base | `nas` + on a voiced base or on a vowel, voiced or not | the IPA chart prints it on the vowel in `ẽ` and ties it to no voicing |
| `◌̊` ring above | no rule | `voi` − on any base, as `◌̥` | the IPA chart prints `ŋ̊`, the ring of "Voiceless" above a descender |
| `◌̍` vertical line above, on a letter with a descender | no rule | read as `◌̩` | the IPA chart: "Some diacritics may be placed above a symbol with a descender, e.g." `ŋ̊`; the placement of the syllabic mark is this table's reading |
| `◌̪` dental | no rule | `distr` + on a coronal | the IPA chart and the Unicode chart ("IPA: dental"); PanPhon's eight dental segments differ from their letters in `distr` alone |
| `◌̺` apical | `distr` − on a coronal | `apical` + on a coronal, `distr` kept | the IPA chart names it, and the Unicode chart ("IPA: apical"); `apical` is this table's |
| `◌̻` laminal | `distr` + on a coronal | `apical` − on a coronal, `distr` kept | the IPA chart names it, and the Unicode chart ("IPA: laminal"); `apical` is this table's |
| `◌̢` retroflexion | no rule | `ant` − on a coronal | the Unicode chart ("IPA: retroflexion"); the reading is this table's |
| `◌͇` equals sign below | no rule | `ant` + on a coronal | the Unicode chart ("IPA: alveolar"); the reading is this table's |
| `◌̣` dot below | no rule | on a vowel, one chart row closer | the Unicode chart ("IPA: closer variety of vowel"); the one-row step is this table's |
| `◌̭` circumflex below | no rule | as `◌̟` | the Unicode chart gives both "fronted articulation" |
| `◌͈` strong articulation | no rule | read; no change | the extIPA chart |
| `◌͉` weak articulation | no rule | read; no change | the extIPA chart |
| `˔` `˕` `˖` `˗` | no rule | as `◌̝` `◌̞` `◌̟` `◌̠` | the Unicode chart names each as the spacing form of its combining mark |

The extIPA chart (revised to 2015) prints `◌͈` as "strong articulation" and `◌͉` as "weak articulation", and gives neither a feature. Both marks read and change no feature.

Korean fortis obstruents are written with `◌͈`, as `k͈ s͈ t͈`. Chang (2007, *UC Berkeley PhonLab Annual Report* 3(3), pp. 1 and 3) writes that the fortis series is "associated with glottal adduction and stiffening". The chart does not link the mark to that setting, and other languages write the mark too (Ewe `f͈` and `v͈`). So `k͈ s͈ t͈` read the same as `k s t`, and the fortis contrast is lost.

### The vertical line above

The IPA chart prints the note "Some diacritics may be placed above a symbol with a descender, e.g." under its diacritics, with `ŋ̊` as the example. Unicode annotates U+030D with "this is not the Greek tonos" and "Marshallese", and gives it no IPA meaning. On a letter with a descender, `◌̍` reads as the syllabic mark `◌̩` placed above the letter, so `ŋ̍` has the vector of `ŋ̩`. A tone letter or tone mark after it makes it a tone bearer, so `segments("ŋ̍˩˧")` is `["ŋ̍˩˧"]`, with the vector of `ŋ̩˩˧`. The segment keeps the mark as written. The reading applies the rule of `◌̩`, so `ɡ̍` and `p̍` are refused as `ɡ̩` and `p̩` are.

A letter has a descender if its glyph has a stem, tail or hook below the baseline. The list is each letter of the feature table that has a glyph in DejaVu Sans (a font embedded in the chart) with its lowest point more than 100 font units below the baseline in a 2048-unit em, minus the clicks, plus `g`, the spelling of `ɡ`, and `ç`, a `c` with a cedilla below. The letters are `g j p q y ŋ ȴ ȵ ȶ ɕ ɖ ɟ ɠ ɡ ɣ ɥ ɧ ɭ ɮ ɰ ɱ ɲ ɳ ɸ ɻ ɽ ʂ ʃ ʄ ʈ ʐ ʑ ʒ ʝ ʮ β χ ç`. The chart prints `ʎ` and `ɬ` on the baseline, so they are not in the list. A letter with no descender does not read: on `n̍` and `a̍` the mark stays unread.

### Marks that stay unread

A mark reads only if a chart states its meaning. These marks occur in PHOIBLE, WikiPron or orthography2ipa and have no statement, so they do not read.

| Mark | What the charts say |
|---|---|
| `ˁ` | The Unicode chart calls it a "typographical alternate for 02BF ʿ", the transliteration of Arabic ain. It does not name `ˤ`. |
| `ʳ` `ʶ` | "r-coloring or r-offglides": the chart does not say which of the two a transcription means. |
| `ˢ` `ˣ` `ᵡ` `ᶲ` `ᵏ` `ᵍ` | Only "≈ superscript" of the letter. A note under `ˠ` says that such modifier letters are "occasionally used in transcription of affricates". The reading is a tied affricate, which needs a reader change and not a diacritic rule, and in Finnish `eˣ` follows a vowel. |
| `ᵊ` `ᵝ` `ᵘ` `ᶢ` | Only "≈ superscript" of the letter. `ᶢ` before a click reads (see the clicks below); elsewhere it stays unread. |
| `◌̵` `◌͓` `◌͠` | The Unicode chart gives no annotation. |
| `↓` | The mark has two meanings. The IPA chart prints it as "Downstep", and the extIPA chart prints it as "ingressive airflow". `segments` drops it as a phrase mark, as it drops the other downstep and upstep marks. On a phone, no feature of the table encodes either meaning. |

### Marks that a base refuses

A rule applies a mark only to the bases that its conditions accept ([why](design.md#a-mark-reads-only-on-the-bases-its-rule-accepts)). A base outside the class makes `vectorize_phones` raise `ValueError`, and the segment is at distance 1 from every other. The table lists what the charts print and the bases that stay refused.

| Mark | What the charts print | Bases that stay refused |
|---|---|---|
| `◌̃` | `ẽ`, a vowel; `h̃` and the class of continuants (Ladefoged and Maddieson 1996, pp. 132 to 133) | voiceless stops: `k̃ p̃`; a nasal: `m̃`; a voiceless trill or tap: `r̥̃ ʀ̥̃ ɾ̥̃ ʜ̃` (the book names fricatives and approximants, and no trill or tap; the table reads `ʜ` as trilled) |
| `◌ʰ` | `tʰ dʰ` (IPA chart), `ʰp` (extIPA chart) | vowels `aʰ`, nasals `m̥ʰ`, liquids `lʰ`, glides `jʰ`, `ʔʰ` |
| `◌ⁿ` | `dⁿ`; before a base, `ᵐb ⁿd ᵑɡ` and prenasalized fricatives (Ladefoged and Maddieson 1996) | vowels `aⁿ`, liquids and glides `ⁿl ⁿw`, glottals `ⁿh ⁿɦ`, glottalic bases `ⁿɓ ⁿtʼ` |
| `◌ʷ` `◌ʲ` | `tʷ dʷ`, `tʲ dʲ` | vowels `uʷ ʊʷ`, `iʲ` |
| `◌ˡ` | `dˡ`, a coronal stop | `nˡ`, `pˡ` |
| `◌̰` | `b̰ a̰`, both voiced | voiceless bases `p̰ k̰ t̰` |
| `◌̩` | `n̩`, a nasal; the Unicode chart spells `ɿ` as `z̩`, so a fricative takes it too | vowels `a̩`, stops `ɟ̰̩` |
| `◌̆` | `ĕ`, a vowel | `ɭ̆`, `ĭ̯` |
| `◌̞` | `β̞`, a fricative that the mark makes an approximant | stops `ɡ̞ k̞ʰ` |
| `◌ʱ` | a name only (Unicode chart: "breathy voiced, murmured") | voiceless clicks `ǃʱ ǀʱ` |
| `◌̼` `◌̻` | `t̼ d̼`, `t̻ d̻` | labial bases `m̼ p̼`, `m̻` |
| `◌ˀ` `◌ː` `◌̈` `◌ʼ` | `ː` once, `ë`, `p’ t’ k’ s’` | `ɑ̰ˀ`, `kːː`, `ẅ`, `ʎʼ` |
| `ᵡ` | "≈ superscript" of `χ` | after an affricate: `ʦᵡ ʣᵡʼ` |

The marks `◌̟ ◌̠ ◌̝ ◌̞ ◌̭ ˖ ˗ ˔ ˕` move a chart vowel along a scale. On a consonant that the rule accepts, `◌̟ ◌̠ ◌̭ ˖ ˗` read and change nothing: `ṱ` reads as `t`. `◌̝ ◌̞ ˔ ˕` accept only a continuant, and on a consonant they follow the examples that the IPA chart prints: "Raised e̝ (ɹ̝ = voiced alveolar fricative)" and "Lowered e̞ (β̞ = voiced bilabial approximant)". The table's rows for the fricative `ʝ` and the approximant `j`, at the palatal place, differ in two features: `son` and `cons`. Thus `◌̝` on an approximant (`son` +, `cont` +, not nasal, trill or tap) sets `son` − and `cons` +, and `◌̞` on a fricative (`son` −, `cont` +) sets `son` + and `cons` −. Every lateral approximant in the table (`l ʎ ʟ ɭ`) is `cons` +, so `◌̞` on a lateral fricative sets `son` + only: `ɮ̞` is a lateral approximant, nearer `l` than `j`. So `ɹ̝` differs from `z` only in `strid` and `hi`. On other consonants the marks change nothing: `r˔` reads as `r`, because a trill is not an approximant.

PanPhon writes a secondary articulation with the features of primary place. The mark then overwrites the place of its base: in PanPhon, `kʲ` and `qʲ` share a vector. Here each mark sets a feature of its own, and the base keeps its place. Thus `kʲ` has the place of `k` and differs from `k` only in `palatalized`. The four feature names belong to this table.

Pharyngealized consonants, such as the Arabic emphatics, have a second constriction high in the pharynx. `◌ˤ` sets `pharyngealized` + for that constriction, and `atr` − for the part of it that retracts the tongue root. A pharyngealized vowel and a vowel with retracted tongue root share `atr` −, but differ in `pharyngealized`: `iˤ` is not `i̙`. [Design choices](design.md#pharyngealization-is-its-own-feature) gives the alternative and the sources.

`◌̘` and `◌̙` set `atr`. This table gives [ATR] a feature of its own and does not read it as vowel height, so the mark keeps `tense` as the base has it. The source is Casali (2007), in [Design choices](design.md#pharyngealization-is-its-own-feature).

Rhoticity `◌˞` colours a vowel. The IPA chart gives the mark a name and no features. PanPhon's rule made `ɚ` high and rounded. This table reads the mark as a colouring that keeps the vowel's height and rounding, and keeps PanPhon's `ant` −. The precomposed letters `ɚ` and `ɝ` read as `ə˞` and `ɜ˞`, and `ɫ`, the chart's example for `◌̴`, reads as `l̴`.

`hi` means a raised tongue body and `lo` a lowered one, so no segment is [+high, +low]. A mark that adds one keeps the other as the base has it. The build stops if a segment is [+high, +low].

### Scales and their ends

The chart's vowel quadrilateral gives three ordered scales: the seven height rows of this table, the three columns, and the rounding steps −, 0, +. A mark moves a vowel one step on its scale, so `e̞` lies between `e` and `ɛ`, and `ɔ̜` between `ɔ` and `ʌ`. A mark at the end of its scale changes nothing: `ɔ̹` equals `ɔ`, because `ɔ` is already rounded, and `ĕ` equals `e`, because `e` is already short. Two other marks also change nothing. `t̺` equals `t`, because PanPhon's `t` is already apical. `d̚` equals `d`, because no feature of the table encodes the release of a stop.

## Letters PanPhon does not list

| Letter | Name | Built as | Source |
|---|---|---|---|
| `ⱱ` | labiodental flap | the manner of `ɾ` with the place of `v` | the IPA chart |
| `ʜ` | voiceless epiglottal fricative | `ħ` with `trill` + | the IPA chart (Other Symbols) and Hassan et al. (2011) |
| `ʢ` | voiced epiglottal fricative | `ʕ` with `trill` + | the IPA chart (Other Symbols) and Hassan et al. (2011) |
| `ʡ` | epiglottal plosive | `ħ` with `cont` −, `voi` − | the IPA chart (Other Symbols) |
| `ȵ` | alveolo-palatal nasal | the manner of `n` with the place of `ɕ` | Unicode chart U+0235 (name), Wikipedia (sound), PHOIBLE 2.0 row |
| `ȶ` | alveolo-palatal plosive | the manner of `t` with the place of `ɕ` | Unicode chart U+0236 (name), Wikipedia (sound), PHOIBLE 2.0 row |
| `ȴ` | alveolo-palatal lateral | the manner of `l` with the place of `ɕ` | Unicode chart U+0234 (name), Wikipedia (sound), PHOIBLE 2.0 row |
| `ᶑ` | retroflex implosive | the manner of `ɗ` with the place of `ɖ` | Unicode chart U+1D91 (name), Wikipedia (sound), PHOIBLE 2.0 row |
| `ɿ` | apical dental vowel | the vector of `z̩` | Unicode chart U+027F: "IPA spelling - 007A z 0329" |
| `ʮ` | labialized apical dental vowel | `ɿ` with `round` + and `lab` +, as `y` has them | Unicode chart U+02AE |

The curl letters `ȵ ȶ ȴ` are Sinological symbols that the IPA does not contain. The Unicode chart gives only their names, under "Additions for Sinology", and Wikipedia states the sound. Their name says "WITH CURL", and the curl is the one of `ɕ` and `ʑ`. The place of `ɕ` is `ant` −, `cor` +, `distr` +, `hi` +, `lo` −, `back` − and `front` +. PHOIBLE 2.0 gives the same letters `anterior` +, where PanPhon's `ɕ` has `ant` −. The table keeps `ant` − so that `ȵ` and `ɕ` share one place, as `ɲ` and `ɕ` do in PanPhon. PHOIBLE agrees on every other place feature. For `ᶑ`, PHOIBLE gives `cg` −, because it codes the implosive with its own feature. PanPhon's `ɗ` has `cg` +, and the table keeps it, so `ᶑ` and `ɗ` differ only in place.

`ᴇ` (U+1D07) and `ᵻ` (U+1D7B) do not read. The Unicode chart gives no meaning for `ᴇ`. For `ᵻ` it says "used with different meanings by Americanists and Oxford dictionaries".

The IPA chart lists `ʜ`, `ʢ` and `ʡ` as the voiceless epiglottal fricative, the voiced epiglottal fricative and the epiglottal plosive. Hassan, Esling, Moisik and Crevier-Buchman (2011, "Aryepiglottic trilled variants of /ʕ, ħ/ in Iraqi Arabic", ICPhS XVII, pp. 831–834) write that "both pharyngeals and epiglottals occur at the aryepiglottic sphincter point of stricture" (p. 831, reporting Esling). They add that sounds heard as epiglottal "are associated either with AE trilled varieties of the simple fricative or approximant or with the default raised-larynx posture of the laryngeal sphincter" (p. 831). This table takes the first reading: `ʜ` and `ʢ` are `ħ` and `ʕ` with `trill` +.

## Spellings that are not IPA

Some transcriptions use a symbol that the IPA chart does not contain. The reader treats each one as the IPA letter it stands for, before it looks up any feature. `vectorize_phones("ʤ")` returns the vector of `d͡ʒ`, and `segments("ʤ")` returns `["d͡ʒ"]`. So `ipa_distance("ɡato", "gato")` is 0.0.

| Spelling | Reads as | Unicode chart annotation |
|---|---|---|
| `g` (U+0067) | `ɡ` | cross reference "→ 0261 ɡ latin small letter script g"; U+0261 is "voiced velar stop" |
| `ʦ` (U+02A6) | `t͡s` | "voiceless dental affricate" |
| `ʣ` (U+02A3) | `d͡z` | "voiced dental affricate" |
| `ʧ` (U+02A7) | `t͡ʃ` | "voiceless postalveolar affricate" |
| `ʤ` (U+02A4) | `d͡ʒ` | "voiced postalveolar affricate" |
| `ʨ` (U+02A8) | `t͡ɕ` | "voiceless alveolo-palatal affricate" |
| `ʥ` (U+02A5) | `d͡ʑ` | "voiced alveolo-palatal affricate" |

The annotations come from the Unicode code charts for U+0000 and U+0250. Chapter 7 of the Unicode Standard says that `ʦ` "is a transcription for the sound that could also be transcribed in IPA as [ t͜s ] ... or [ t͡s ]". The chart calls `ʦ` and `ʣ` dental, and the table's `s` and `z` are alveolar. The reading follows the common IPA pairing, not the place word. The full rows, with their sources, are in `phonematcher/data/spellings.json`. To add a spelling, add a row there with the chart annotation as its source, and add its pair to `tests/test_spellings.py`.

## Letters with no tie bar

The IPA chart says: "Affricates and double articulations can be represented by two symbols joined by a tie bar if necessary." (Other Symbols, IPA chart revised to 2015/2005). So a transcription may leave the tie bar out when the two symbols are one segment. `vectorize_phones` reads such a segment as the one with the tie bar:

```python
from phonematcher import segments
from phonematcher.features import vectorize_phones

vectorize_phones("ts") == vectorize_phones("t͡s")   # True
vectorize_phones("kp") == vectorize_phones("k͡p")   # True
segments("ts")                                      # ['t', 's']
```

The reader puts a tie bar between each two base letters and reads the result. A tie that `compose_tie` has no reading for stays unread: `ab`, `ɑi`, and the three-letter `bvf` and `dzs`, because a fricative tied to a fricative has no reading. For the same reason `ʧ͡f` and `ʤ͡v` stay unread.

A letter that repeats the one before it is a geminate, not a tie: `nn` and `tt` stay unread. A glottal letter (`ʔ h ɦ`) beside another letter is two segments or glottal reinforcement, not one segment, so `ʔt`, `th` and `tɦ` stay unread. A click after a velar or uvular letter (`k ɡ ŋ q ɢ ɴ`) is that letter tied to the click: `kǀ` is `k͡ǀ`. The IPA Handbook says: "Since any click involves a velar or uvular closure, it is possible to symbolize factors such as voicelessness, voicing, or nasality of the click by combining the click symbol with the appropriate velar or uvular symbol" (section 2.5, p. 10). Thus a tie of a click and its velar or uvular letter is the click, with its airstream (`velaric` +) and its place, and `voi` and `nas` come from the velar or uvular letter: `ɡ͡ǃ` is voiced, `ŋ͡ǃ` is voiced and nasal, and `k͡ǃ` is voiceless. A click after any other letter stays unread. The letter may also follow the click, and the tie reads the same: `ǃ͡q` is `q͡ǃ`, and a mark on the rear letter reads as on the letter-first tie (`ǃ͡qʰ` is `q͡ǃʰ`). The letter before the click is the usual order. Untied, a click and a rear letter stay unread: `ǃq` has no reading. A tie of a click and any other letter, or of more than two letters, also stays unread: `t͡ǃ`, `ǃ͡s`, `ǃ͡x` and `k͡ǃ͡x` have no reading. The velar or uvular letter may carry a combining mark, as in `ŋ̊͡ǃ`, but not a modifier letter such as `ʷ`, because the tie takes only `voi` and `nas` from it. A small `ᶢ` before a click is the voiced velar closure, written small: `ᶢǃ` is `ɡ͡ǃ`. A small `ᵑ` or `ᶰ` before a click is the nasal click in the same way: `ᵑǃ` is `ŋ͡ǃ` and `ᶰǃ` is `ɴ͡ǃ`, voiced and nasal. A small `ⁿ` or `ᵐ` names no velar or uvular closure, so `ⁿǃ` stays a click that is nasal and not voiced. Ladefoged and Maddieson (1996, *The Sounds of the World's Languages*, p. 264) write the back closure "by writing a symbol for a velar or uvular consonant before the symbol for the click type", and mark voicing "by choosing between, k, g, ŋ" and the other letters. The velar or uvular letter does not set the place of the click, so `k͡ǃ` and `q͡ǃ`, and `ɡ͡ǃ` and `ɢ͡ǃ`, have the same vector and distance 0. Miller, Brugman, Sands, Namaseb, Exter and Collins (2009, "Differences in airstream and posterior place of articulation among Nǀuu clicks", *Journal of the International Phonetic Association* 39(2), abstract) show with ultrasound "that the posterior constrictions in clicks are not produced at the ‘velar’ place of articulation, and that posterior place differs with anterior place". They conclude that "the contrast between ‘velar’ and ‘uvular’ clicks proposed for the related language ǃXóõ is likely also one of airstream and that a contrast solely in terms of posterior place would be articulatorily impossible". A rear place feature taken from the letter would therefore state a contrast that this source does not support, so the matcher does not add one.

A click tied to `χ` reads as the click with a delayed, fricated release: `ǃ͡χ` and `χ͡ǃ` are `q͡ǃ` with `delrel` + and `strid` +, the values that the affricate `q͡χ` has. Miller et al. (2009, pp. 149 and 152, the sentence runs across the figure pages) write of the fricated pulmonic release of a click: "the segment is a manner contour (affricate), as well as an airstream contour", and (p. 152) "The fricated release ... is characterized by a distinct 'scraping' sound, as would be expected of a uvular or uvulo-pharyngeal fricated release". A click tied to an ejective uvular reads as the click with `cg` +, as `qʼ` has it: `ǃ͡qʼ` is `q͡ǃʼ`, and `qʼ͡ǃ` reads the same as `ǃ͡qʼ`, as `kʼ͡ǃ` does as `ǃ͡kʼ` and `χʼ͡ǃ` does as `ǃ͡χʼ`. Miller et al. (p. 152) write: "the ejected release of the linguo-glottalic click in figure 9d looks and sounds like an ejected uvular fricative", and (p. 132, Table 1, note b) "There is extensive variability in the degree of frication in uvular glottalic affricates, which ranges from no audible frication to strong frication noise between the stop burst and the glottalic release". Because the frication varies, `ǃ͡χʼ` reads as `ǃ͡qʼ`, and it has no `delrel`. Only `χ` and `χʼ` read after a click. `ǃ͡ɢʱ`, `ᵏʼǃ`, and a click and `χ` with no tie bar (`ǃχ`) stay unread, because no source in the list writes them.

Only a segment given whole is read this way. `segments` keeps `ts` in running text as two segments, `t` and `s`, because the same two letters are two sounds in many words. Use `segments("t͡s")` or write the tie bar to make one.

A mark before such a segment applies to it as to a listed one. `ʰts` is `t͡s` with `sg` +, and `ᵐɡb` is `ɡ͡b` with `nas` +. A superscript nasal letter before an affricate, tied or not, adds `nas` + to it, as a nasal tied before it does: `ⁿd͡z` and `ⁿdz` equal `n͡d͡z`.

## Other changes

| Segment | Feature | Value | Source |
|---|---|---|---|
| `ɹ` | `hi` | 0 | Hayes (2009) CSV |
| `ɹ` | `round` | − | Hayes (2009) CSV |
| `h` `ɦ` | `son` | − | Hayes (2009) CSV |
| `h` `ɦ` | `cons` | − | Hayes (2009) CSV |
| `ʔ` | `son` | − | Hayes (2009) CSV |
| `ʔ` | `cons` | + | Hayes (2009) CSV |

PanPhon gives `h` and `ɦ` [+son, +cons] and `ʔ` [+son, −cons]. With those values, `h` is nearer `ʀ` than `x`, and `ʔ` is nearer `j` than `k`. The Hayes CSV values put the three letters with the obstruents. Because `ʔ` is [−son], the rule of `◌̩` refuses `ʔ̩`, as it refuses the other syllabic stops.

Every IPA letter has its own vector, and a test checks this. To add a change, add an entry to `overrides.json` and run the build. Then add a test that fails without the entry.

## Diacritics

`vectorize_phones` reads a segment that the table does not list as its longest listed base plus the diacritics after it. Each diacritic sets the features of its rule, in order, if the base meets the rule's conditions. For example, `ɐ̥` is `ɐ` with `voi` −.

PanPhon lists 6,367 segments, many with diacritics, such as `ɐ̃` and `kʷʰ`. The table takes all of them except the 50 stacks on `ɫ`, which `vectorize_phones` reads as `l̴` with the same marks, and the 10 tone rows (the five tone letters `˩ ˨ ˧ ˦ ˥`, each also with `ˤ`), which `phonematcher.tone` reads. It adds the ten letters above: 6,317 segments. The build reads each listed segment in the same way: its longest listed base, then the rules of its marks. A listed stack thus has the same vector as an unlisted one, and a test checks this for every listed stack. A mark that has no rule takes the difference that PanPhon records between the segment and its base letter.

Some marks come before their base. A superscript nasal letter (`ᵐ ⁿ ᵑ ᶬ ᶮ ᶯ ᶰ`) before an obstruent makes it prenasalized, as in `ⁿd`, `ᶮɟ` and `ⁿs`: it adds `nas` +, as a nasal tied before the obstruent does, so `ⁿs` equals `n͡s`. Ladefoged and Maddieson (1996, *The Sounds of the World's Languages*, pp. 118 to 119) name the classes: "prenasalized stops (including affricates), prenasalized fricatives, prestopped nasals, and, perhaps, prenasalized trills", "often notated by a superscript nasal symbol preceding the stop symbol". They add: "We do not know of any cases of prenasalized lateral or central approximants", so `ⁿl`, `ⁿj` and `ⁿw` stay unread. The book calls h "the voiceless approximant h" (p. 132), so `ⁿh`, `ⁿhʷ` and `ⁿɦ` also stay unread. The book also says: "Pre- and postnasalization do not seem to occur with glottalic consonants. We know of no cases of prenasalized implosives. Prenasalized ejectives are at best marginal" (p. 119), and it judges the Zulu strings of nasal and ejective not to be one prenasalized segment. So an implosive or an ejective after a nasal mark stays unread, as `ⁿɓ`, `ⁿɗ`, `ⁿtʼ` and `ⁿkʼ`. A creaky or glottalized pulmonic stop, as `ⁿb̰` or `ⁿdˀ`, is not glottalic and still reads. Two marks joined by a tie bar act as the two marks: `ᵑ͡ᵐk͡p` equals `ᵑᵐk͡p`. `ʰ` before a stop makes a preaspirated stop, as in `ʰt`. Each takes the rule of the same mark after a base.

A tie bar joins two symbols into one segment. `t͡ʃ` and `t͜ʃ` are the same affricate. Without a tie bar, `tʃ` is two segments. A tie bar with no symbol on one side does not read: `vectorize_phones` raises `ValueError` for `͡ǃ`, `͡k` and `ǃ͡`. At the start of a word, `segments` keeps the tie bar on the next segment, so `ipa_distance` raises `ValueError` in strict mode for `͡ǃa`. Without strict mode it costs `͡ǃ` as an unread segment and warns.

PanPhon lists 23 tied pairs, such as `t͡ʃ`, `k͡p` and `ɡ͡b`, each with its diacritic stacks. A tied segment that is not listed is built from its parts, right to left:

| Parts | Result | Example |
|---|---|---|
| a nasal, then an obstruent | the obstruent with `nas` +, as `ᵐb` | `m͡b` equals `ᵐb` |
| a stop, then a fricative | the fricative with `cont` −, `delrel` +, and `sg` or `cg` + if either part has it | `t̠͡ʃ` equals `t͡ʃ` |
| two stops or two nasals | a double articulation: a feature one part leaves at 0 takes the other's value, an articulator (`lab`, `cor`, `hi`, `back`) either part uses is +, and other features the parts set apart are 0 | `ŋ͡m͡ɡ͡b` equals `ᵑɡ͡b` |

The rule gives the listed vector for 18 of PanPhon's 23 pairs. For `b͡β`, `p͡ɸ`, `ɖ͡ʐ` and `ʈ͡ʂ`, PanPhon sets `hi` and `lo` to 0, but its fricatives have −. For `ɟ͡ʝ`, PanPhon sets `cor` + and `distr` +, and `front` 0, but `ʝ` has `cor` −, `distr` 0 and `front` +. The listed rows of these five stay as PanPhon has them.

Other ties raise `ValueError`. Two sonorants, such as `l͡j`, and a fricative before a stop have no reading here.

### Diphthongs

`segments` splits a tie between two vowels into a vowel and a non-syllabic vowel: `a͡i` gives `a` and `i̯`, as `ai̯` does. The IPA chart names ◌̯ "Non-syllabic", and `i̯` takes the rule of that mark, [−syl]. A tie reads as a falling diphthong. Write a rising diphthong with its glide marked, as `i̯a` or `i̯͡a`, and the second vowel stays syllabic. A tie between two consonants still joins them, so `t͡ʃa͡i` gives `t͡ʃ`, `a` and `i̯`. A diphthong thus costs as two segments in a word distance. Against `a` the distance is 0.5, one deletion of `i̯`. A plain `ai` gives two vowels, `a` and `i`, because the string does not say whether it is a diphthong or a hiatus. So `a͡i` against `ai` or `a.i` costs 0.3244, the syllabic feature alone, and `a͡i` against `aj` costs 0.2294.

A diphthong has no vector of its own, so `vectorize_phones` raises `ValueError` for `ai`, `a͡i` and `ei̯` as one segment: read `a` and `i̯` alone. [Design choices](design.md#a-diphthong-is-two-segments) gives the alternatives and the sources.

## Distance

`feature_distance(a, b)` compares two segments feature by feature. The values count as + = 1, 0 = 0 and − = −1. Each feature adds its weight times half the difference of the two values:

| Values | Cost of the feature |
|---|---|
| same | 0 |
| 0 against + or − | half the weight |
| + against − | the full weight |

A tone pitch counts as its number, so a tone feature adds its weight times half the difference of the two pitches. The total is divided by 9.5, the sum of the weights of the first 36 segment features (`apical` and the tone features are outside the sum, so a pair that `apical` does not separate keeps its distance), and a result above 1 is cut to 1. So a pair with no tone has the distance that the segment features give, and a tone adds to it. A segment that cannot be read is at distance 1 from all other segments.

The weights of features 0 to 21 are PanPhon's. Two chart vowels are always nearer to each other than a vowel is to a stop or a fricative. The weights are not tuned to one language. A variant pair can thus be farther apart than a contrast: `ʁ`/`ʀ` is 0.158 but `ʁ`/`k` is 0.118, because a trill and a fricative differ in manner.

## Tone

A tone is a sequence of pitch levels from 1 (extra low) to 5 (extra high), written after its syllable. It is four features of the segment that carries it: the last vowel or syllabic consonant before the tone in its word. A tone with no such segment stays a segment of tone letters:

```python
segments("má")       # ['m', 'a˦']
segments("ma˦")      # ['m', 'a˦']
segments("ma²¹⁴")    # ['m', 'a˨˩˦']
segments("tam˧˧")    # ['t', 'a˧˧', 'm']
segments("˥˩")       # ['˥˩']
segments("ni˨˩˦꜔꜒")  # ['n', 'i˨˩˦', '˧˥']
```

A vowel carries one tone. A second tone after it, such as the surface tone of a sandhi form written in left-stem letters, stays a tone segment of its own.

A length mark (`ː`, `ˑ`) or a combining mark (U+0300 to U+036F) written after a tone belongs to the vowel right before the tone. The tone letters mark the end of the syllable, so a mark after them can only describe the vowel that carries the tone. Thus `a˥ː` is `aː˥` and `a˥̃` is `ã˥`, with the same segments, spans and vectors:

```python
segments("a˥ː")     # ['aː˥']
segments("a˥̃")      # ['ã˥']
segments("ma˥ː")    # ['m', 'aː˥']
```

The span of the vowel holds the tone letters and the mark. When a coda stands between the vowel and the tone, as in `tam˧ː`, the mark cannot join the span of the vowel without covering the coda. The tone and its mark then stay one segment `˧ː`, which is not a phone and costs 1. A mark after a tone also ends the tone run, so `a˥ː˧` is `aː˥` and a tone segment `˧`.

A modifier letter after a tone has no base to describe, because the letters of a tone are not a sound. Before a stop, `ʰ` or a prenasal mark belongs to that stop, as in `a˥ʰt`, which gives `a˥` and `ʰt`. With no stop after it, as in `ma˥ʰ`, `a˧ʷ` or word-final `a˧ⁿ`, it stays on the tone letters. The segment `˥ʰ` is not a phone, so it costs 1 against all other segments. No source defines a pitch for it, and the table does not guess one.

The IPA chart prints each tone diacritic beside a drawing of a tone letter or a contour. This table reads each diacritic as the tone letters that match the drawing:

| Diacritic | Tone letters | Chart name |
|---|---|---|
| `◌̋` | `˥` | Extra high |
| `◌́` | `˦` | High |
| `◌̄` | `˧` | Mid |
| `◌̀` | `˨` | Low |
| `◌̏` | `˩` | Extra low |
| `◌̌` | `˩˥` | Rising |
| `◌̂` | `˥˩` | Falling |
| `◌᷄` | `˧˥` | High rising |
| `◌᷅` | `˩˧` | Low rising |
| `◌᷈` | `˧˦˧` | Rising-falling |

Superscript digits are tone numerals: the digit is the level, so `²¹⁴` is `˨˩˦`. The left-stem tone letters `꜒` to `꜖` have the levels of `˥` to `˩`. A run of tone letters is one tone, also after a tone diacritic: `má˥` has the tone `˦˥`. A run of tone letters splits where it changes between right-stem letters, left-stem letters and numerals. Sandhi notation uses this: in `ni˨˩˦꜔꜒`, `˨˩˦` is the underlying tone and `˧˥` is the surface tone.

Some marks are not read and are dropped like stress marks. The chart lists downstep `ꜜ` and upstep `ꜛ` with the level tones, but they change the pitch of the tones after them, and a tone here is the contour of one syllable only. Global rise `↗` and global fall `↘` belong to the intonation of a phrase. The neutral-tone numeral `⁰` has no level.

A tone gives its pitch at the start, the middle and the end of the syllable, by linear steps between its levels. Each pitch is the Chao level as (level − 3) / 2, from −1 to 1. These are the features `tone_start`, `tone_mid` and `tone_end`, and `tone_is` marks a toned segment. Two toned vowels are compared by their features. A toned vowel against the same vowel with no tone costs `tone_is` at half its weight and each pitch at half its weight times its distance from 0, so a missing tone costs less than a missing sound, and a missing mid tone costs least. A segment with no tone has `None` in all four tone features.

Two tone segments with no vowel are compared by `tone_distance`: the mean difference of the three pitches, divided by four, the range from `˩` to `˥`. Thus `˥` and `˩` are at 1, `˥` and `˦` at 0.25, and `˧˥` and `˩˥` at 0.25. A tone segment has no phone features, so no feature distance exists for it against a phone. The substitution cost of two tone segments is the square root of `tone_distance`. The substitution cost of a tone segment against a phone is 1, the same as deleting one segment and inserting the other (2 × 0.5). A TTS voice that holds a tone as a token of its own reads it with `tone_levels` (see [Tones](tones.md)).

The pitch scale is linear and not fitted to perception data. The search index ignores tones, so a query finds a word with any tone, and the score ranks the same tone first.

## Rebuilding

Install the `build` extra, which holds `panphon==0.22.2` and `pyyaml`, then run `python scripts/build_features.py`. [Add a segment](add-a-segment.md#3-rebuild-the-table) shows the run. The build prints the number of segments in, added and out, the number of value changes and the number of diacritic rules. It stops if a change's recorded old value does not match the table, or if a segment is [+high, +low].

---
[← Add a segment](add-a-segment.md) · [Home](index.md) · [Segments →](segments.md)
