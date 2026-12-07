---
title: Pali NLP Tools
type: tracker
aliases: [Tools, Pali Tools Tracker]
updated: 2026-12-02
checked: 2026-12-02
review: 2027-03-01
---

[[index|Pali NLP]] › Landscape › Pali NLP Tools

![[Pali NLP Tools Banner.jpg]]

# 🧰 Pali NLP Tools: what already exists, and what we use

> [!abstract] In brief
> You don't have to wait for this project to get NLP-style help with Pāli. **Dictionaries with built-in sandhi splitting, readers with grammar-aware search, aligned translations, and research toolkits already exist**, and several are on your Mac right now. This page lists them by what they do for you, says which ones you have installed, and shows which pieces this project *uses* and which few it *builds*. Athena's detailed survey with licences is [[Existing Pali Tools]]; this page is the friendly, kept-current version.

---

## ✅ On your Mac today

| Tool | What it does for you | How to use it |
|---|---|---|
| 📖 **DPD in Apple Dictionary** | The Digital Pāḷi Dictionary, "high-quality Pāḷi dictionary lookup in multiple formats":[1] grammar, root, meanings, inflection tables | Select any Pāli word in any app → **Ctrl-Cmd-D** |
| 📚 **GoldenDict-ng + DPD** | The full DPD entry, plus other Pāli dictionaries side by side | Select a word → **⌘C ⌘C** |
| 🪷 **Simsapa Dhamma Reader** | "A sutta reader and Pāli dictionary application"[2] with "fulltext search with Pāli declension matching"[2] and "Pāli text gloss analysis"[2] | Open Simsapa; search a word and see every inflected form found |
| ☸️ **pali-nlp** (this project) | Study pages with splits, grammar, meanings, Sujato's English, and hand-written Grammar and Notes | Ask an AI assistant: *"study MN 62"* → page appears in Tipitaka › study |

## 🗂️ The landscape, by job

| Job | Tool | What it is | Licence / access | Our verdict |
|---|---|---|---|---|
| 📖 **Dictionary + sandhi splits** | **Digital Pāḷi Dictionary (DPD)** | "A freely-available, non-commercial project";[1] its database can be used "with Python or any other language"[1] | Free, non-commercial ([[Existing Pali Tools]]) | ✅ **Use**: our dictionary and splitter, updated monthly |
| ↔️ **Aligned Pāli and English** | **SuttaCentral bilara-data** | Holds "translations, root texts, and other data from the Bilara translation app",[3] line by line | CC0 ([[Existing Pali Tools]]) | ✅ **Use**: every study page's English |
| 🪷 **Reading + search** | **Simsapa** | Reader with declension-aware search, gloss export, and a "command line interface… for humans and AI agents"[2] | Apache-2.0 ([[Existing Pali Tools]]) | 🔍 **Try**: installed; a possible tutor back-end later |
| 📜 **Immersive reading** | **Digital Pāli Reader (DPR)** | "A tool much like a hard-copy language reader" with the canon and "multiple dictionaries"[4] | CC BY-NC-SA 4.0 ([[Existing Pali Tools]]) | 💡 **Learn from**: mature reading design |
| 🔬 **Research toolkit** | **Dharmamitra** | NLP, OCR, search and "intertextuality exploration" for "Sanskrit, Pāli, Classical Chinese, and Tibetan"[5] | Permissive, per project | 💡 **Watch**: research grade, not yet packaged for Pāli parsing |
| ✂️ **Tokenizer** | **paltok** (Dharmamitra) | A Pāli SentencePiece tokenizer[6] | Research code | 💡 **Watch** |
| 🧩 **Word-segmented canon** | **BuddhaNexus segmented-pali** | The whole canon, commentaries included, split into words | Licence to verify ([[Existing Pali Tools]]) | 🔍 **Scoring resource**, once the licence is clear |
| 📦 **The full canon + commentaries** | **CSCD (VRI)** | The Chaṭṭha Saṅgāyana edition | Non-commercial, attribution; kept local ([[Design]]) | ✅ **Use**: the source for commentary study pages |

## 🔨 Use or build: the whole picture

```mermaid
flowchart LR
  subgraph USE["✅ We use (built by others)"]
    DPD["DPD<br/>dictionary + splits"]
    BIL["bilara-data<br/>aligned English"]
    CS["CSCD<br/>canon + commentaries"]
  end
  subgraph BUILD["🔨 We build (the glue)"]
    F["over-split filter<br/>+ ranker"]
    SP["study pages<br/>+ notes"]
    CO["concordance<br/>+ commentary aligner"]
    TU["tutor CLI<br/>'not found', never a guess"]
  end
  USE --> BUILD
```

**The principle:** extend, don't rebuild (Roy, 2026-10-29, [[Decisions]]). We build only what nobody has: the context-aware choice between readings, study pages tuned to *your* Known Words, the commentary-to-sutta aligner, and a tutor that cites or says "not found".

## 📡 How this page stays current

New tools are added when Athena's surveys or the Coven find them; each entry is checked at its source. **Next review: 2027-03-01.** Spotted something? Drop it in Inbox.

Related: [[Pali NLP in Plain English]] · [[Research in Pali NLP]] · [[Existing Pali Tools]] · [[UX and Surfaces]] · [[Design]]

## Sources

[1] https://github.com/digitalpalidictionary/dpd-db — Digital Pāḷi Dictionary \(dpd-db\) README
    > "DPD is a freely-available, non-commercial project, providing high-quality Pāḷi dictionary lookup in multiple formats."
    > "Use the database with Python or any other language"
[2] https://github.com/simsapa/simsapa — Simsapa Dhamma Reader README
    > "A sutta reader and Pāli dictionary application."
    > "Fulltext search with Pāli declension matching"
    > "Pāli text gloss analysis with export formats"
    > "Command line interface \(@simsapa/cli npm package\) for humans and AI agents"
[3] https://github.com/suttacentral/bilara-data — SuttaCentral bilara-data README
    > "The bilara-data repository contains the published and unpublished translations, root texts, and other data from the Bilara translation app."
[4] https://github.com/digitalpalireader/digitalpalireader — Digital Pāli Reader README
    > "The Digital Pāli Reader is a tool much like a hard-copy language reader. The tool includes the Pāli canon and related scriptures. It includes multiple dictionaries to facilitate reading the scriptures."
[5] https://dharmamitra.github.io/dharmamitra-guides — Dharmamitra documentation: about the meta-platform
    > "Dharmamitra is a meta‑platform that bundles state‑of‑the‑art NLP, OCR, information‑retrieval, and intertextuality exploration components for anybody working with the Ancient Asian languages Sanskrit, Pāli, Classical Chinese, and Tibetan."
[6] https://raw.githubusercontent.com/dharmamitra/paltok/master/README.md — dharmamitra/paltok: Pāli tokenizer README
    > "spmtrain --input=paliforsentencepiece.txt --modelprefix=palispm --vocabsize=4000"
