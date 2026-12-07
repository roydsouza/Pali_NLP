---
title: Research in Pali NLP
type: tracker
updated: 2026-12-02
checked: 2026-12-02
review: 2027-03-01
---

[[index|Pali NLP]] › Landscape › Research in Pali NLP

![[Pali NLP Research Banner.jpg]]

# 🔬 Research in Pali NLP: the state of the science

> [!abstract] In brief
> **Pāli NLP is a small field standing on Sanskrit's shoulders.** Sanskrit has had serious computational work for over a decade, and its methods carry over well because the two languages share sandhi, rich endings and long compounds. Pāli-specific research is thinner: a rule-based sandhi study (2019), a Pāli tokenizer, a 2026 review of sandhi methods, and, newest and most relevant to us, **PaliBench (2026)**, the first careful benchmark of AI translation from Pāli to English. Most practical progress comes from tool-builders (DPD, SuttaCentral, Dharmamitra) rather than papers. This page tracks the work, what it means for us, and the gaps nobody has filled yet.

*Newest first in each group. Evidence labels: 🔵 peer-reviewed · 🟡 preprint or listing · 🔮 our read.*

---

## 🗺️ The field at a glance

```mermaid
flowchart TB
  SK["🕉️ Sanskrit NLP<br/>segmentation, parsing,<br/>byte-level models"] -->|"methods carry over"| PA
  PA["☸️ Pāli NLP<br/>sandhi rules, tokenizers,<br/>translation benchmarks"]
  TB["🧰 Tool-builders<br/>DPD · SuttaCentral ·<br/>Dharmamitra"] -->|"data + dictionaries"| PA
  PA --> US["📖 This project<br/>study pages, tutor,<br/>translation workstation"]
```

---

## ✂️ 1. Splitting words: sandhi and segmentation

| Work | When | What it found | Evidence | Why it matters to us |
|---|---|---|---|---|
| **Splitting the Joined Word** (CVMI 2026, IEEE) | 2026 | "A Review of Computational Sandhi Analysis with Implications for Pali Text Processing"[7] | 🟡 listing only; full text not read | The first survey aimed at Pāli. To read in full when published. |
| **ByT5-Sanskrit** (Nehrdich, Hellwig, Keutzer) | 2024 | A byte-level model that "outperforms previous data-driven approaches by a considerable margin and matches the performance of the current best lexicon-based model" for Sanskrit segmentation;[2] "more robust to data not covered by external linguistic resources"[2] | 🟡 preprint | The strongest candidate method if DPD's splitter ever falls short. Would need Pāli training data. |
| **Pāli Sandhi: a computational approach** (Basapur, Shivani V, Nair) | 2019 | A rule-based grammar for Pāli sandhi, presented at the Sanskrit Computational Linguistics Symposium[4] | 🔵 peer-reviewed | Rules but no released tool. Useful for edge cases and tests. |
| **Sanskrit word segmentation with neural networks** (Hellwig, Nehrdich) | 2018 | Models that "tokenize Sanskrit by jointly splitting compounds and resolving phonetic merges (Sandhi)", learning "solely on parallel versions of raw and segmented text"[3] | 🔵 peer-reviewed (EMNLP) | Shows that segmented text alone can train a splitter. BuddhaNexus's segmented Pāli canon could be that text. |

**Where we stand (🔮):** DPD's built-in splitter already covers most forms, so this project wraps it and adds a filter and a scorer rather than training a model ([[Design]]). The open question is the words where DPD offers several splits (23 of the 126 split-bearing words in the three pilot suttas; see [[Progress Log]]); that's where a learned ranker could help.

## 🔤 2. Tokenizers and language models for Pāli

| Work | When | What it is | Evidence |
|---|---|---|---|
| **paltok** (Dharmamitra) | — | A Pāli tokenizer: SentencePiece (a 4,000-piece vocabulary)[6] trained on the BuddhaNexus segmented canon[6] | 🟡 research code |
| **Dharmamitra** | active | "A meta‑platform that bundles state‑of‑the‑art NLP, OCR, information‑retrieval, and intertextuality exploration components" for "Sanskrit, Pāli, Classical Chinese, and Tibetan"[5] | 🟡 project docs |

**Gap (🔮):** no public, Pāli-specific language model or part-of-speech tagger with published accuracy that we know of. Morphology still comes from dictionaries.

## 🌐 3. Translation and AI

| Work | When | What it found | Evidence |
|---|---|---|---|
| **PaliBench** (Metzger, Phophichit) | 2026 | "A benchmark for Pali-to-English translation"[1] built from passages "aligned with independent English translations by Bhikkhu Sujato, Bhikkhu Thanissaro, and Bhikkhu Bodhi".[1] It "contains 1,700 passages spanning 8,389 segments and approximately 345,000 tokens".[1] Testing ten large language models found "strong cross-metric concordance in system rankings alongside substantial variation in reliability and semantic outlier rates".[1] | 🟡 preprint |

**Why it matters to us (🔮):** three things. (1) It uses the same segment IDs as our pinned bilara-data, so its passages could become a test set for any draft-translation feature. (2) It confirms what the [[Product]] page assumes: models are useful but unreliable, so drafts must be checked line by line. (3) It's sutta-only; **nobody has benchmarked commentary or sub-commentary translation**, which is exactly our pilot ([[Plan]] D3).

## 🔗 4. Parallels and alignment

Dharmamitra's predecessor BuddhaNexus mapped parallel passages across the canon in several languages, and its segmented Pāli corpus covers the commentaries and sub-commentaries too (details on [[Pali NLP Tools]] and [[Existing Pali Tools]]). **Gap (🔮):** no published tool aligns a *commentary* line to the *sutta* line it explains. That's our planned commentary aligner ([[Plan]] B5).

---

## 🕳️ The gaps this project could fill (🔮)

| Gap | Why it's open | Our plan |
|---|---|---|
| Choosing the right split and parse *in context* | Dictionaries list readings; nothing ranks them for Pāli | The Phase 1 ranker, scored on the gold passages ([[Status]]) |
| Commentary ↔ sutta alignment | No tool or paper | [[Plan]] B5 |
| Benchmarks for commentary translation | PaliBench covers suttas only | Our MN 118 sub-commentary pilot could become one |
| A tutor that refuses to guess | Chatbots answer from memory | The `pali` CLI's "not found" contract ([[Design]]) |

## 📡 How this page stays current

Athena's surveys and the Coven's reading feed new papers here; each entry is checked at its source before it's listed. **Next review: 2027-03-01.** To suggest a paper, drop it in Inbox.

Related: [[Pali NLP in Plain English]] · [[Pali NLP Tools]] · [[Existing Pali Tools]] · [[Pali Courses and Grammars]] · [[Design]]

## Sources

[1] https://arxiv.org/abs/2605.16881 — Metzger and Phophichit \(2026\): PaliBench, a multi-reference blueprint for classical-language translation benchmarks \(arXiv abstract\)
    > "This article introduces PaliBench, both a benchmark for Pali-to-English translation and a reusable method for constructing multi-reference translation benchmarks for classical languages."
    > "aligned with independent English translations by Bhikkhu Sujato, Bhikkhu Thanissaro, and Bhikkhu Bodhi"
    > "The resulting benchmark contains 1,700 passages spanning 8,389 segments and approximately 345,000 tokens."
    > "We use it to evaluate ten contemporary large language models with complementary metrics, finding strong cross-metric concordance in system rankings alongside substantial variation in reliability and semantic outlier rates."
[2] https://arxiv.org/abs/2409.13920 — Nehrdich, Hellwig and Keutzer \(2024\): One Model is All You Need: ByT5-Sanskrit \(arXiv abstract\)
    > "We evaluate ByT5-Sanskrit on established Sanskrit word segmentation tasks, where it outperforms previous data-driven approaches by a considerable margin and matches the performance of the current best lexicon-based model."
    > "It is easier to deploy and more robust to data not covered by external linguistic resources."
[3] https://aclanthology.org/D18-1295 — Hellwig and Nehrdich \(2018\): Sanskrit word segmentation using character-level recurrent and convolutional neural networks \(EMNLP\)
    > "The paper introduces end-to-end neural network models that tokenize Sanskrit by jointly splitting compounds and resolving phonetic merges \(Sandhi\)."
    > "our models do not require feature engineering or extern linguistic resources, but operate solely on parallel versions of raw and segmented text"
[4] https://aclanthology.org/W19-7513 — Basapur, Shivani V and Nair \(2019\): Pāli Sandhi, a computational approach \(ISCLS, ACL Anthology\)
    > "Pāli Sandhi – A computational approach"
    > "Proceedings of the 6th International Sanskrit Computational Linguistics Symposium, pages 181–192"
[5] https://dharmamitra.github.io/dharmamitra-guides — Dharmamitra documentation: about the meta-platform
    > "Dharmamitra is a meta‑platform that bundles state‑of‑the‑art NLP, OCR, information‑retrieval, and intertextuality exploration components for anybody working with the Ancient Asian languages Sanskrit, Pāli, Classical Chinese, and Tibetan."
[6] https://raw.githubusercontent.com/dharmamitra/paltok/master/README.md — dharmamitra/paltok: Pāli tokenizer README
    > "scripts for transforming the json formatted text from https://github.com/BuddhaNexus/segmented-pali into tsv-format"
    > "spmtrain --input=paliforsentencepiece.txt --modelprefix=palispm --vocabsize=4000"
[7] https://cvmi2026.coeptech.ac.in/paper/splitting-the-joined-word-a-review-of-computational-sandhi-analysis-with-implications-for-pali-text-processing-in-devanagari — CVMI 2026 \(IEEE, COEP Pune\): Splitting the Joined Word, a review of computational sandhi analysis for Pāli \(paper listing\)
    > "Splitting the Joined Word: A Review of Computational Sandhi Analysis with Implications for Pali Text Processing in Devanagari"
