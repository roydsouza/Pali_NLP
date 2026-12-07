---
title: Survey of Existing Pali Tools
type: survey
status: done — Athena, 2026-11-27; to be folded into [[Design]]
updated: 2026-11-27
---

[[index|Pali NLP]] › [[Existing Pali Tools]]

![[Existing Pali Tools Banner.jpg]]

# 📚 Survey of Existing Pali Tools

*Athena, 2026-11-27. Covers dictionaries and readers, text corpora, segmentation and alignment tools, and academic work. Each entry says what it does, its licence, and whether we should use it or build. Sources are numbered and listed at the end.*

## The landscape in one line

No off-the-shelf product does what this project needs — a local, licence-clear, Obsidian-integrated reading and translation pipeline — but four projects give us most of the raw material: **DPD** (dictionary + splitter), **SuttaCentral's bilara-data** (segment-aligned texts and translations), the **BuddhaNexus corpus** (word-segmented canon including commentaries), and **Simsapa's CLI** (a working example of exposing a Dhamma engine to agents).

## Dictionaries and lexicography

- **Digital Pāḷi Dictionary (DPD).** A "freely-available, non-commercial project, providing high-quality Pāli dictionary lookup in multiple formats"[4], revised monthly with versioned releases. Beyond lookup it ships a **Deconstructor** (sandhi/compound splitting), inflection tables, word-frequency data, a grammar dictionary, and variant readings[1]. It is programmatically consumable: "Use the database with Python or any other language"[4]. Licence: **CC BY-NC-SA 4.0**[4] — usable for our non-commercial project, not for a commercial product. It is already our pinned source (`~/.local/share/pali-nlp/dpd/current`). **Use, don't build.** It is the spine of the dictionary layer.
- **Other dictionaries** (PED, CPD, NCPED, DPPN) are packaged for GoldenDict/MDict in DPD's other-dictionaries releases[1] — useful as secondary lookups, same integration path if needed.
- **Simsapa Combined Dictionary** includes PTS, DPPN and NCPED[1]; available through Simsapa's own database.

## Readers and study apps

- **Simsapa Dhamma Reader.** Desktop reader with "fulltext search with Pāli declension matching", side-by-side Pāli/translations, gloss analysis of Pāli passages, browser/notes plugins, and — importantly for us — a **CLI and localhost API designed for agents**: "`simsapa` is the command-line version of the app's data engine: search the suttas and the Pāli dictionaries from the terminal, gloss Pāli text … Every command prints plain text, or one JSON document with `--json`, so it suits agents as well as people", with OpenCode/Claude skill integration[3]. Code licence **Apache-2.0**[5]. **Don't rebuild; possibly don't even integrate yet** — our `pali` CLI targets Obsidian study pages, a different surface — but it is the closest prior art and its data is Apache-licensed if we ever want to borrow dictionaries or gloss logic.
- **Digital Pāli Reader (DPR).** The classic: "a downloadable web application for immersive study of the Pāli language and the Tipitaka", with multiple dictionaries, used by "Buddhist monks … Universities … and lay users"[6]. Licence **CC BY-NC-SA 4.0**[6]. Mature reading experience, little machine-accessible layer. **Use as a reader; don't build on it** (the codebase is legacy JS).
- **Tipiṭaka Pali Reader** and other DPD integrations (dhamma.gift, ePitaka, Tipitakapali.org)[1] are distribution surfaces, not NLP infrastructure.

## Texts, corpora and alignment

- **SuttaCentral bilara-data.** Root texts, translations, variants and comments keyed by **segment ID** (`"mn1:1.1": "Evaṁ me sutaṃ—"`), with a hard rule that all SuttaCentral-supported translations are **CC0**[10]. This is the project's translation-alignment substrate and already pinned. **Use.**
- **BuddhaNexus segmented-pali.** The whole Pāli canon — suttas from SuttaCentral's segmented texts, commentaries (aṭṭhakathā), ṭīkā and anya from CSCD — segmented at word level; it is the input corpus for BuddhaNexus's neural matcher[13]. **Use as a scoring resource** for the sandhi pilot: it is effectively a machine-produced gold standard of split points, and free (data derived from VRI/Dhamma Society texts). Verify licence attribution before redistribution.
- **SuttaCentral pali sources repo** — archived 2021, public-domain source files "used to generate the pali texts and commentaries"[8]; useful provenance note, not a tool.
- **BuddhaNexus / DharmaNexus.** Cross-language semantic parallels across the canon; backend GPL-3.0, archived July 2025, live instance frozen on 2022 code; development moved to the dharmamitra org (DharmaNexus), which also hosts a Pāli tokenizer ("paltok": SentencePiece + FastText over the segmented corpus)[9][11]. Their live match API is not packaged for local reuse. **Build our own concordance** (Plan B4) using their data inputs, not their code.
- **DharmaNexus org tools** (dharmamitra): paltok (Pāli tokenizer: SentencePiece vocabulary + FastText vectors over ~784k lines)[11], aligners (bertalign-based mitra-aligner), POS/segmentation taggers for Tibetan and Chinese[9]. Research grade; nothing packaged for Pāli parsing.

## Sandhi / splitting, academic

- **Pāli Sandhi – a computational approach** (Basapur, Shivani V, Nair, ISCLS 2019, ACL): "discusses complexities involved in creating a computational grammar for sandhi tool in Pāli language"[12]. Rule-grammar approach; no released tool. The 2026 review "Splitting the Joined Word" (CVMI 2026) surveys computational sandhi analysis with Pāli implications[14]. **Nothing here to license or reuse; cite and move on.** DPD's Deconstructor (with its ~852k pre-computed splits already pinned) remains our splitter of record; the plan's hand-rule filter on top of it stands.

## Use-vs-build verdict

| Need | Use | Build |
|---|---|---|
| Dictionary, lemmata, splits | DPD database (pinned) | over-split filter only |
| Aligned Pāli↔English | bilara-data (pinned) | concordance over it |
| Word-segmented canon incl. commentaries | BuddhaNexus segmented-pali (evaluation set) | our scorer |
| Reading experience | Obsidian study pages | — |
| Semantic parallels across languages | DharmaNexus (concept) | local concordance + parallel-passage finder |

## Sources

[1] https://digitalpalidictionary.github.io — Digital Pali Dictionary Docs — Welcome
[3] https://github.com/simsapa/simsapa — Simsapa Dhamma Reader repo
[4] https://github.com/digitalpalidictionary/dpd-db — dpd-db repo: Digital Pali Dictionary
[5] https://raw.githubusercontent.com/simsapa/simsapa/main/LICENSE.txt — Simsapa LICENSE.txt \(Apache-2.0\)
[6] https://github.com/digitalpalireader/digitalpalireader — Digital Pali Reader repo
[8] https://github.com/suttacentral/pali — suttacentral/pali — public-domain Pali source files \(archived\)
[9] https://github.com/dharmamitra/dharmanexus — DharmaNexus repo \(active development\)
[10] https://github.com/suttacentral/bilara-data — SuttaCentral bilara-data \(segment-aligned texts; CC0\)
[11] https://raw.githubusercontent.com/dharmamitra/paltok/master/README.md — dharmamitra/paltok — Pali tokenizer
[12] https://aclanthology.org/W19-7513 — Basapur, Shivani V, Sivaja Nair 2019: Pāli Sandhi – A computational approach \(ISCLS\)
[13] https://github.com/BuddhaNexus/segmented-pali — BuddhaNexus segmented-pali — segmented Pali corpus
[14] https://cvmi2026.coeptech.ac.in/paper/splitting-the-joined-word-a-review-of-computational-sandhi-analysis-with-implications-for-pali-text-processing-in-devanagari — CVMI 2026: Splitting the Joined Word \(review of computational sandhi analysis with implications for Pali\)
