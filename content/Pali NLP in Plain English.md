---
title: Pali NLP in Plain English
type: primer
aliases: [Start Here, Primer, What is Pali NLP]
updated: 2026-12-02
checked: 2026-12-02
---

[[index|Pali NLP]] › Pali NLP in Plain English

![[Pali NLP Primer Banner.jpg]]

# ☸️ Pali NLP in Plain English: Start Here

> [!abstract] In brief
> **NLP (natural language processing) is teaching computers to read human language**: to split it into words, name each word's grammar, look it up, and find where else it occurs. **Pāli is a hard case** for that: its words fuse together at the edges, each noun can take dozens of endings, and two thousand years of commentary sit on top of the texts. This project points NLP at one goal: **helping you read the Buddha's words in Pāli, and later translate commentaries nobody has translated.** This page explains what NLP is, why Pāli needs it, what it gives you, and how a session actually works.

---

## 🤖 1. What is NLP, anyway?

You already use NLP every day: spell-checkers, voice assistants, translation apps, search engines that know "running" and "ran" are the same verb. Underneath, nearly all of them do the same handful of jobs:

| NLP job | What it means | Pāli example |
|---|---|---|
| ✂️ **Tokenizing** | finding where words start and stop | spotting the words in a line of text |
| 🔗 **Splitting (sandhi)** | pulling apart words that sounds have fused | *tathāgatopi* → *tathāgato* + *api* |
| 🌱 **Lemmatizing** | finding a word's dictionary form | *bhikkhave* → *bhikkhu* |
| 🏷️ **Parsing (morphology)** | naming the grammar | *bhikkhave*: masculine, vocative, plural |
| 📖 **Glossing** | giving the meaning | "monks!" |
| 🔍 **Concordance** | every other place a word occurs | all the suttas that use *ekāyano* |
| ↔️ **Alignment** | matching a line to its translation, or a commentary to the line it explains | Pāli segment ↔ Sujato's English |
| 🌐 **Translation** | turning a whole sentence into another language | the end goal, done with a human in charge |

Modern NLP comes in two flavours. **Rule and dictionary tools** know the grammar and look things up; they're exact and can say "I don't know". **Statistical and neural models** (including the large language models behind chatbots) learn patterns from lots of text; they're fluent but can invent answers. This project leans on the first kind and only lets the second kind help where it can be checked.

## 🪷 2. Why Pāli needs it

Pāli is beautiful and stubborn. Three things make it hard to read, for people and computers alike:

- **Words melt into each other.** When one word ends in a vowel and the next begins with one, they fuse (*sandhi*). *tathāgatopi* is two words; a dictionary lookup on the fused form finds nothing.
- **Endings carry the meaning.** A noun can appear in eight cases and two numbers, across three genders, and verbs are richer still. The same ending can mean several things, so *which* reading is right depends on the sentence.
- **The texts sit inside a tradition.** The suttas have commentaries (*aṭṭhakathā*), and the commentaries have sub-commentaries (*ṭīkā*). Much of that layer has **no English translation at all** (see [[Untranslated CSCD Texts]]).

A teacher handles all three in their head. NLP can put a patient, tireless teaching assistant beside every word, if it's honest about what it doesn't know.

## 🎁 3. What it gives you

| Without the tools | With them |
|---|---|
| Stop at every word, reach for the dictionary, guess the split | Every word's split, dictionary form, grammar and meaning one glance away |
| The same unknown word ambushes you in the next sutta | **Known Words** grows, and the help thins as you learn |
| "Where else does the Buddha say this?" takes hours | A concordance answers in seconds *(planned)* |
| Grammar books feel abstract | Each grammar topic shown in the sutta line you're actually reading |
| A commentary line with no translation is a wall | The commentary line, the sutta line it explains, every word glossed and every earlier use of the phrase, side by side *(the goal)* |

**And one firm rule:** every answer cites its source (the dictionary entry and the text line), and a word the tools can't resolve says **"not found"**, never a guess.

## 🧱 4. How it's built, in one picture

```mermaid
flowchart LR
  T["📜 The texts<br/>Pāli canon + commentaries<br/>Sujato's English"] --> E
  D["📖 The dictionary<br/>DPD: words, grammar,<br/>sandhi splits"] --> E
  E["⚙️ The engine<br/>split → parse → gloss<br/>(pali-nlp)"] --> S["📖 Study pages<br/>in the Tipitaka vault"]
  N["✍️ Hand-written Grammar<br/>and Notes, checked by Minerva"] --> S
  E --> TU["💬 The tutor<br/>ask an AI assistant"]
  E --> C["🃏 Flashcards<br/>(planned)"]
```

The raw materials already exist, built by others with great care:
- **The Digital Pāḷi Dictionary (DPD)**, "a freely-available, non-commercial project, providing high-quality Pāḷi dictionary lookup in multiple formats",[1] which also ships sandhi splits for hundreds of thousands of forms (our locally pinned copy is tracked on Status).
- **SuttaCentral's bilara-data**, which "contains the published and unpublished translations, root texts, and other data" behind SuttaCentral,[2] keyed line by line, so each Pāli line has its English partner.
- **The Chaṭṭha Saṅgāyana (CSCD) edition** of the whole canon with its commentaries, kept locally.

What this project adds is the glue: the engine that joins them, the study pages, the honesty rules, and the tests that check every change. → [[Design]] for the full blueprint · [[Pali NLP Tools]] for what others have built

## 🧭 5. A study session, step by step

1. **Pick a sutta** from a [study cluster ↗](https://roydsouza.github.io/Tipitaka/study/Clusters/Study-Clusters) (Meditation, Dependent Origination, Not-self, the Six Senses), or ask an AI assistant: *"study MN 62"*.
2. **Read the Pāli line first.** Then peek at Sujato's English beneath it.
3. **Stuck on a word?** Open **Words** under the line, or select the word and press **Ctrl-Cmd-D** for DPD in Apple Dictionary.
4. **Puzzled by the grammar?** Open **Grammar** and **Notes** where the line has them: hand-written explanations, checked by Minerva.
5. **Still puzzled?** Ask an AI assistant: *"why is lokasmiṃ in that form?"* She answers from the dictionary and the text, with citations.
6. **Know a word now?** Add it to [Known Words ↗](https://roydsouza.github.io/Tipitaka/study/Known-Words); next time the page is made, it stops explaining that word.


## 🔬 6. What about AI translation?

Large language models can now produce passable Pāli-to-English translations, and researchers have started measuring them carefully. A 2026 benchmark, PaliBench, points out that standard tests "typically compare a system output against a single reference translation, even though classical texts often support multiple faithful renderings".[3] Testing ten models, it found they ranked consistently, but with "substantial variation in reliability and semantic outlier rates".[3]

**Our stance (🔮):** a model may *draft*, but every line is checked against the dictionary and decided by you. You're the translator of record. → [[Research in Pali NLP]]

---

## 🗺️ Where to go next

| You want… | Read |
|---|---|
| 🙋 **To start reading** | Your Part → the [MN 118 study page ↗](https://roydsouza.github.io/Tipitaka/study/MN-118/MN-118-Study) |
| 🧰 **To see what tools already exist** | [[Pali NLP Tools]] |
| 🔬 **The science** | [[Research in Pali NLP]] |
| 🎨 **How it should look and feel** | [[Product]] → [[UX and Surfaces]] |
| 🏗️ **How it's built** | [[Design]] |

## Sources

[1] https://github.com/digitalpalidictionary/dpd-db — Digital Pāḷi Dictionary \(dpd-db\) README
    > "DPD is a freely-available, non-commercial project, providing high-quality Pāḷi dictionary lookup in multiple formats."
[2] https://github.com/suttacentral/bilara-data — SuttaCentral bilara-data README
    > "The bilara-data repository contains the published and unpublished translations, root texts, and other data from the Bilara translation app."
[3] https://arxiv.org/abs/2605.16881 — Metzger and Phophichit \(2026\): PaliBench \(arXiv abstract\)
    > "Yet standard translation benchmarks are poorly suited to such materials: they typically compare a system output against a single reference translation, even though classical texts often support multiple faithful renderings that differ in terminology, register, and interpretation."
    > "finding strong cross-metric concordance in system rankings alongside substantial variation in reliability and semantic outlier rates"
