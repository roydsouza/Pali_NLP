---
title: Design
type: design
status: revs 1–4 passed review (Lilith 3ce4838, Minerva a7f52ee); rev 5 (2026-12-03) documents what exists and adds the JSON contract — pending re-review
updated: 2026-12-03
---

[[index|Pali NLP]] › Design

![[Design Banner.jpg]]

# 🏗️ Design

> [!success] Passed review, 2026-11-27 — rev 4
> Written by Nemesis against [[Plan]] and the reviewed revision brief (2026-10-29). **Rev 2 answered Lilith's FAIL on `e7a1783`** (split fallthrough, tokenizer contract, unresolved-vs-partial rule, miss contract, `known add` validation, sutta-ID pinning). **Rev 3 answered Minerva's FAIL-pending** (CSCD not public domain, bilara CC0 separate from Sujato's permission, DPD analyses relabeled as fixtures, BuddhaNexus out of scored ratchets, scratch/traversal rules, local-vs-public split). **Rev 4 applies both reviewers' alignments verbatim** (Lilith: the pin matches the code's ID grammar and the abstain threshold is named; Minerva: the one-line CSCD quote limit is a project limit, not a licence grant) — no new content. **Lilith PASSed `3ce4838`; Minerva PASSed `a7f52ee`.** Phase 1 may start. *(Post-merge note, 12:58: the study code is merged — `main` at `8924beb`, study pages regenerated — and two of the four v0 limits are already dead in code; see §4. Rev 4.1, 13:30: Lilith's two 12:52 notes answered — the known-limits/normalize NFC contradiction was an uncommitted edit, now committed; and the n→ṃ retry is scoped as a miss-only fallback with provenance flagging and a blast-radius gate, split-contract item 7.)*

> [!note] Rev 5 — 2026-12-03 (Nemesis, caretaker), after the 11-28→12-02 catch-up (`da4c187`)
> Reading ran far ahead of this document: there are now **36 study pages across four layers** (sutta, commentary, sub-commentary, and the Pucchavissajjana), **35 hand-written Notes files**, **13 Grammar topic pages** and **four clusters**, none of which revs 1–4 described. Rev 5 adds **§4a** (the notes-file workflow, as it actually works), the **`--source`/`--page`** arguments for the commentary layers (§5.1), and the **JSON contract** — every `pali` command answers with either a citation or "not found", in one machine-readable shape, so any future surface is a client of the same engine (§5.1, per [[UX and Surfaces]]' engine-first recommendation, which I adopt). **§7 gains the two hand-written paths** (`study/notes/`, `study/Clusters/`). Engine order in [[Status]] is confirmed as written: fix the 3 failing tests → wrap and score the splitter → `pali.db` → the `pali` CLI. **Rev 5 needs Lilith's and Minerva's eyes** on §4a and the JSON contract before the CLI work starts; revs 1–4's contracts are unchanged.

*The vault is the product; this repo is the tooling; the reading happens in Tipitaka.* One deterministic pipeline, one local database, three surfaces Roy already uses. No new application, no bulk data in any vault.

## 1 · Purpose

Help Roy read Pāli, with tools that split, parse, gloss and cross-reference every word — then let Roy and the Coven translate texts that have no English translation. The learning surfaces ([[How It Will Work]]) come first; the commentary tools (concordance over canon *and* commentaries, commentary aligner) serve the translation goal.

## 2 · Sources — pinned by version

| Source | What | Version | Where | Licence |
|---|---|---|---|---|
| **SuttaCentral bilara-data** | Pāli root texts + Sujato's English, **segment-aligned by ID** — the Pāli↔English alignment comes nearly free | **2026-11-27** · rev `1916f653` (branch `published`, sparse; 12,001 files) | `~/.local/share/pali-nlp/bilara/src` (pin record: `PIN.md`) | **Repo CC0** (translations CC0 by SuttaCentral's rule) — recorded separately from Sujato's explicit permission. **Sujato's English additionally under his explicit permission to Roy: Sujato + SuttaCentral credit on every generated page and dataset** |
| **DPD** | Digital Pāḷi Dictionary database: 89,763 headwords, 852,425 pre-computed sandhi/compound splits (`lookup.deconstructor`), inflection tables | **2026-10-26** | `~/.local/share/pali-nlp/dpd/current/dpd.db` | CC BY-NC-SA 4.0 — published DPD-derived artifacts carry Bodhirasa attribution, the DPD release/version used, and the licence terms |
| **CSCD** | Full Chaṭṭha Saṅgāyana: canon, commentaries, sub-commentaries (VRI edition, XML mirror) | **2026-11-27** · rev `f588771` | `~/.local/share/pali-nlp/cscd/src` | **Not public domain.** VRI terms: non-commercial use **with VRI attribution**; kept local, never bulk-published; written permission pending (Minerva, 2026-11-27) |
| **Known Words** | Roy's learned-vocabulary list, one word per line (ṃ spelling) | lives in Tipitaka | `Tipitaka/study/Known Words.md` | Roy's own list |
| **Reference set** | Split/lemma fixtures for the ratchet — **DPD-derived** (labeled: release, lookup key/headword ID, exact split provenance) plus expert-annotated items where found; Minerva checks provenance | re-checked at each release | `~/pali-nlp/tests/gold/` | from the sources above |

Nothing bulk is committed to the repo or stored in any vault: sources are pinned outside iCloud, the database is built, and the repo holds code, docs and small test fixtures only.

### Use or build — the survey verdict

From [[Existing Pali Tools]] (Athena, 2026-11-27): no off-the-shelf product does what this project needs, and nothing that exists is rebuilt.

- **Dictionary, lemmata, splits — use DPD (pinned);** we build only the over-split filter.
- **Aligned Pāli↔English — use bilara-data (pinned; translations CC0);** we build the concordance over it.
- **A machine-made scorer reference — BuddhaNexus segmented-pali:** the canon *including* commentaries, machine word-segmented; useful for the sandhi pilot's scoring **only after** its corpus licence and attribution are verified (§6) — and even then as a reference, never gold.
- **Prior art, not rebuilt:** Simsapa's agent CLI (Apache-2.0; a different surface than our `pali` CLI) and DharmaNexus's matchers (their data inputs, never their code — our concordance stays local and licence-clear).
- **Academic sandhi work (ISCLS 2019; CVMI 2026 review):** cited, nothing to license or reuse. DPD's Deconstructor stays the splitter of record.

## 3 · The database — `pali.db`

A local SQLite database at `~/.local/share/pali-nlp/db/pali.db`, built by the repo's `pali-build` from the pinned sources. It is a **cache**: everything in it is reproducible from the pinned sources, so it is never committed and can be rebuilt at any time.

| Table | Holds | From |
|---|---|---|
| `segments` | every segment: ID, sutta, tree (sutta / commentary / sub-commentary), language, text | bilara; CSCD |
| `tokens` | normalized word forms per segment, in order | pipeline |
| `analyses` | form → lemma(s), grammar, short meaning (DPD) | DPD |
| `splits` | form → parts, with provenance (`dpd` / `rule`) | DPD deconstructor + the filter (§4) |
| `concordance` | headword → every segment where it occurs (canon **and** commentaries) | pipeline |
| `frequency` | headword counts across the corpus (drives card order and graded reading) | pipeline |
| `known_words` | snapshot of Roy's list, so pages thin as he learns | Tipitaka list |
| `alignment` | commentary lemma ↔ root-text segment (Phase for D) | pipeline, later |

A build manifest records the source versions, row counts and build time, so any page or answer can say exactly what it was built from. Sujato's English is stored per segment with its licence note carried through to every generated page.

## 4 · The engine — the `pali_nlp` package

It **extends** the existing package (12 commits on `main`, 19 tests): an ingester, a DPD lemmatizer, frequency and a graded reader, a vocabulary writer, SRS cards — plus, on the `study-v0` branch under review, `pali-study` (interlinear study pages) and the DPD expansion module (`lemmas`, `from_ascii`, `en_to_pali`, `pali_to_en`, `frequency(lemma)`).

Pipeline: **normalize → tokenize → split → parse → gloss → concordance, grading, SRS.**

- **Normalize** — vault spelling → DPD spelling: lower-case, ṁ→ṃ, apostrophes dropped, **Unicode NFC applied before the tokenizer**, so a decomposed *a* + macron and *ā* are the same token. *(study-v0 applies NFC from `2bb3949`; the contract test stays.)*
- **Tokenize** — contract, stated because the tokenizer must survive the attack surface: one script run per token (a mixed-script run is never one token); letters only, no digits; **an apostrophe may appear once inside a token** (*sabb'eva*); **a second apostrophe starts a new token**.
- **Split (the new core)** — **DPD's deconstructor first**; its ~852k splits and the author's own warning about over-splitting shape the rest:
  1. DPD is asked for **all** its splits, not just its first;
  2. a candidate split is kept **only when every part resolves on its own** — each part hits the DPD lookup table or headword list; a split with an unresolved part is **discarded, never printed** (today's pages print a partial split; that dies here);
  3. a small closed set of hand rules **filters** the survivors for over-splitting (the proposal's ~40 rules become filters, not a primary splitter);
  4. **rejection has a defined fallthrough:** if no candidate survives, the token is *unresolved* — the page and the CLI print "not in DPD" and nothing more;
  5. among the survivors, DPD's own order ranks first; Phase 1's deliverable is a **scored ranker** over the survivors, adopted only if it beats the "first fully-resolving DPD split" baseline on the reference set (§6);
  6. custom rules are added **only where the reference-set evaluation shows a gap**, each with a test.
  7. **Variant fallback, scoped (Lilith's blast-radius rule):** a final *n*→*ṃ* retry exists **only for tokens already marked miss**, never as a corpus-wide normalize pass; a token it resolves keeps **both keys** and flags provenance `variant`, so the citation shows the path. Promotion of any variant rule requires its blast radius measured on the corpus — genuinely non-sandhi final-*n* forms (*brahman*) are the risk class — and the pilot fixtures do not yet measure it.
- **Parse** — form → candidate lemmas with grammar. Phase 1's scored, context-aware choice acts **only when it is confident — confidence means a stated threshold: a score margin over the next-best candidate, tuned on the reference set and recorded with the pilot's numbers.** Below the threshold it abstains, and the candidates are **listed** (up to three, DPD's order) with nothing silently chosen. The context-free `ebt_count` rule is demoted from default to **tie-break among already-listed candidates** — so the v0 limit dies by demotion, not by being kept. Grammar readings are listed, never silently chosen.
- **Gloss** — lemma → short meaning (DPD), with the DPD entry as citation.

**Known limits today (v0):** headword chosen without context; no context reading of grammar. *(Two of the original four limits died at merge: NFC-before-tokenizing and the partial-split rule landed on `main` at `8924beb` (`2bb3949`) with the three study pages regenerated — the contract tests stay so the pilot can't regress them. The split contract's ranker work now targets the two remaining limits.)*

**Retired:** the old Stage 1C `pali-write`, which injected vocabulary callouts into mūla files. The study pages replace it — non-destructive, regenerable, and they keep mūla files read-only (§7).

## 4a · The study corpus and the notes-file workflow (rev 5)

**What now exists** (as of 2026-12-02): 36 generated study pages (`Tipitaka/study/`), of which four are the MN 118 layer set — sutta, commentary (Suttavaṇṇanā), sub-commentary, and the Pucchavissajjana — each generated from its own vault source file and carrying its own hand-written Notes. Beside them: 35 Notes files (`study/notes/`; SN 56.11 has none, and that is fine), 13 Grammar topic pages (`study/Grammar/`), and four thematic clusters with an index (`study/Clusters/`).

**The notes-file contract** — the part of the system that is hand-written, and the part regeneration must never damage:

1. **One file per text**, at `Tipitaka/study/notes/<ID> Notes.md`, hand-written by an AI assistant and checked by Minerva. It is never generated and never overwritten by the pipeline.
2. **Keyed by the line's normalized Pāli text**, not by line number: numbers shift with regeneration, words do not. The generator matches a study-page line to its note by exact text (after the §4 normalize step), so **the same line shows its note at every occurrence** — the ānāpānasati lines shared by MN 118 and AN 10.60 resolve to the same note on both pages, which is why AN 10.60's notes may say "The breathing lines are as in MN 118" and link instead of repeating (MN 118 Notes).
3. **A line with no note gets no callout** — silence is the default, and `(+n)`-style summaries are generated, never invented. SN 56.11 currently has no Notes file and its study page is complete without one.
4. **A note whose line no longer exists is reported at regeneration**, never silently dropped: the generator lists orphaned notes in its output and the caretaker folds or deletes them by hand.
5. **Notes are prose, not data**: they may link Grammar pages, cluster pages, and sibling Notes (as AN 10.60 does), may carry the checker's name and date, and are edited in place. The generator reads them; it never writes them.
6. **The `notes:` frontmatter** on a generated page points at its Notes file (e.g. `study/notes/AN 10.60 Notes.md`), so the page and its notes travel together and the link survives regeneration.

**Clusters and Grammar pages** are hand-written AI assistant work (`study/Clusters/`, `study/Grammar/`), read-only to the pipeline, listed in the generated Study Index but never regenerated by it. The write table (§7) gains both paths.

**Commentary layers and the quote limit (§9) reconciled:** a commentary or sub-commentary study page displays the Pāli of its vault source file with whatever English that file carries (today, Galena's page-level translation work) — that is local, non-commercial use with VRI attribution, inside the §9 terms. The §9 "at most a line" limit governs what may leave the laptop (a public page, a published dataset), not what a local study page may show Roy.

## 5 · Surfaces

1. **The `pali` CLI** — one command surface the AI assistants call; every answer carries its citations (segment ID + DPD entry), and **never comes from model memory alone**:
   - `study <sutta>` — generate the study page (exists as `pali-study`). **The sutta ID is pinned** to the code's grammar: `^[a-z]{2,5}\d{1,4}(\.\d{1,4}){0,2}$` (*mn118*, *sn56.11*, *an1.2.3*); anything else is refused before any file is touched, and the generated filename derives from the validated ID alone (`<ID> Study.md`) — the §7 write table binds the argument, not the chat string. **Rev 5 — commentary layers:** `study` gains `--source <layer>` (the registered layer path: `mula`, `atthakatha`, `tika`, …; the vault's registered source files only) and `--page <section>` (a section ID such as `§144`); the filename derives from the validated ID and layer (`<ID> <Layer> Study.md`), and the §7 write table binds both arguments. A commentary page's English comes from the vault source file, not the engine.
   - `gloss <form>` — "what is this form?" → lemma, grammar, meaning, DPD entry;
   - `occur <word>` — "where else does it occur?" → segment refs from the concordance;
   - `quiz <sutta>` — vocabulary quiz from the database;
   - `known add <word>` — append to Known Words (at Roy's word) and regenerate affected pages. **Validated, not appended raw:** the word is normalized and must resolve to a DPD headword directly or through its inflections; anything else is refused with the reason, reported, and never written.
   - **The miss contract:** a lookup that does not resolve prints `not found` with the query echoed — and nothing else. The tutor may paraphrase *only* what the CLI printed; a meaning the CLI did not print may not be spoken.
   - **The JSON contract (rev 5, engine-API-first):** every subcommand accepts `--json` and prints exactly one machine-readable object: `query`, `found` (true/false), `results[]` — each result carrying its **citation** (segment ID or vault source path + DPD entry) and **provenance** (`dpd` / `rule` / `variant`), with `text` fields byte-identical to what the human output printed. **Cite or say not found:** a miss is `{"found": false, "query": "…"}` and nothing more. **Every surface is a client of this JSON** — the tutor, a future Obsidian plugin, a future web page ([[UX and Surfaces]]' Phase 3 gate compares two such clients) — and a surface may paraphrase only fields the JSON actually printed, extending the miss contract to every consumer. The engine never grows a second, surface-specific answer path; if a surface needs something the JSON lacks, the JSON gains the field, with a test.
2. **Study pages** — `Tipitaka/study/<ID> Study.md`, generated, marked *do not edit by hand*, regenerated on demand or on a new DPD release or known-words change; `Study Index.md` lists them.
3. **The tutor** — an AI assistant conversation (the herdr windows). The AI assistant runs the `pali` CLI and answers from its output, so lookups are deterministic and token-free; the model only reads and explains. **Token budget:** the CLI prints compact citations; a tutoring turn targets ≤ ~1,000 model tokens, and the AI assistant spend caps apply. The deferred local-MLX tutor stays deferred.
4. **Flashcards** — the existing `pali-srs`, extended (Plan A4): cards from the words Roy actually meets that are not yet in Known Words, ordered by canon frequency.
5. **Concordance & commentary tools** (Plan B4/B5, Phase 3) — the concordance covers canon and commentaries (a commentary quoting a sutta we already have in English is the biggest single help to a translator); the commentary aligner links each commentary lemma to its line in the root text, by exact quotation match first, then frequency-assisted alignment, scored on checked samples.

## 6 · The ratchet

- **Reference set, honestly labeled (Minerva, 2026-11-27):** DPD's own analyses are **regression fixtures, not independent gold** — they cannot validate the dictionary they come from. Each fixture is stored **DPD-derived**, with its DPD release, lookup key/headword ID and exact analysis/split provenance. Expert-annotated material, where found, is the independent gold; **Minerva checks provenance** before anything enters the set. Roy judges usefulness, never grammar.
- **BuddhaNexus segmented-pali is held out of scored ratchets** until its corpus licence and attribution are verified; then it joins as a machine-produced *scorer reference* — still not gold.
- **Regression suite** — runs before every change to the engine; a change that moves a fixture score backwards does not merge.
- **Blind judging** wherever a model is involved in a scoring step.
- **Adoption gate:** a new DPD, bilara or CSCD release is downloaded, verified, rebuilt and **adopted only if the ratchet holds** (§8).

## 7 · Write paths — exact, for sandbox enforcement

| Path | Who writes | What |
|---|---|---|
| `Tipitaka/study/<validated ID> Study.md`, `Study Index.md` | the pipeline | generated pages only; the ID is the pinned CLI grammar (§5); regenerable |
| `Tipitaka/study/<validated ID> <Layer> Study.md` | the pipeline | commentary/sub-commentary pages, from `--source`/`--page` (§5, rev 5); regenerable |
| `Tipitaka/study/notes/*.md` | an AI assistant, checked by Minerva | hand-written Grammar and Notes (§4a); keyed by line text; **never generated, never overwritten**; orphaned notes are reported, not dropped |
| `Tipitaka/study/Clusters/*`, `Tipitaka/study/Grammar/*` | an AI assistant | hand-written cluster and grammar pages (§4a); read-only to the pipeline |
| `Tipitaka/study/Known Words.md` | an AI assistant, at Roy's word | append-only list |
| `Tipitaka/Inbox.md` | the caretaker (me) | intake, folded into pages |
| **nothing else in Tipitaka** | — | mūla, meta, tutorials and paths stay read-only to the pipeline |
| **Pali NLP vault** (this vault) | the caretaker | project pages |
| `~/pali-nlp` | the Coven, by review | code, docs, tests; **no data, no databases** (small test fixtures only) |
| `~/.local/share/pali-nlp/` | the pipeline + Galena | pinned sources (`dpd/`, `cscd/`, `bilara/`), build cache, `db/pali.db`, `logs/` |
| `~/.local/share/pali-nlp/` scratch | the pipeline | temporary/atomic outputs (`.tmp`, `.part`), caches and logs — **inside this root only**, never beside the vaults or in the repo |

Any write outside these paths is a defect: report it, don't extend it. **Symlink traversal is rejected at every write path** (a symlink may not carry a write outside its allowed root), and **the pinned source trees are read-only to the pipeline** — writes land in build outputs and scratch, never in `bilara/`, `cscd/` or `dpd/`.

## 8 · Keeping current

A monthly check for new DPD, bilara and CSCD releases (the DPD updater already runs by launchd on the 28th). A new release is downloaded, verified by checksum and tag, rebuilt into `pali.db`, and **adopted only if the ratchet holds** — otherwise it is kept aside and reported. Galena owns this check; the engine never re-pins a source by itself.

## 9 · Licences — private/local use vs public release, per source

- **Pāli root texts** (the ancient texts themselves): public domain — locally and in any release.
- **bilara-data:** repo **CC0** — local use and derived datasets carry CC0; **Sujato's English additionally rests on his explicit permission to Roy**: local use is settled, any public release keeps the **Sujato + SuttaCentral credit** on every generated page and dataset.
- **CSCD (VRI):** **not public domain.** Local, non-commercial use **with VRI attribution**; **no bulk publication** of CSCD-derived text. Pages quote at most a line with attribution — **a cautious project limit, not a licence grant** (the VRI FAQ covers saving text for use, not redistribution); written permission pending before anything wider. *Correction 2026-11-27 (Minerva): the mirror/upstream carries no public-domain declaration.*
- **DPD:** **CC BY-NC-SA 4.0** — local use fine; anything DPD-derived that is *published* carries Bodhirasa attribution, the DPD release/version used, and the same licence terms.
- Any public release of the repo ships the credits and licence notes above; bulk data stays uncommitted, so only code and docs are public — and **CSCD-derived bulk data is never public** (above).

## 10 · Open questions

1. **`pali.db` committed?** Default: no (rebuilt from pinned sources) — and now doubly so: a released copy would carry CSCD-derived text under VRI's non-commercial terms. Not a size question any more; it's off the table unless CSCD permission changes it.
2. **A4/A5 detail** — flashcard cadence and tutor shape wait for Roy's verdict on the MN 118 study page ([[Decisions]], 2026-11-27).

*Review asks — **Lilith:** tokenizer and splitter edge cases (Unicode, apostrophes, niggahīta, adversarial sandhi), deconstructor-output parsing, CLI robustness. **Minerva:** bilara/CSCD/DPD licence scope, the credit lines, reference-set provenance — including BuddhaNexus's licence attribution before its scores enter any ratchet.*
