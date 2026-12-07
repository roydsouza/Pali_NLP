---
title: Pali NLP
type: dashboard
cssclasses: [dashboard]
aliases: [Pāli NLP, Pali NLP Dashboard]
tags: [dashboard, pali, nlp, project]
updated: 2026-12-02
---

![[Pali NLP Banner.svg]]

# ☸️ Pali NLP — learning to read the Buddha's own words

**What this is:** a project to help Roy **learn Pāli and read the Tipiṭaka closely**. It splits the sound-merged words (sandhi), names every word's dictionary form and grammar, lays Bhante Sujato's English beside each Pāli line, finds every other place a word occurs, and tutors on demand, always with citations and never from guesswork.

**This vault is where you understand and track the project.** The reading itself happens in the **Tipitaka vault**. The code lives in the public **[pali-nlp repository](https://github.com/roydsouza/pali-nlp)**.

> [!tip] 🌱 New here? Start with **[[Pali NLP in Plain English]]**
> What NLP is, why Pāli needs it, what it gives you, and how a study session works, in a ten-minute read. Then **[[Your Part]]**: what's ready, what to do, and what's waiting on you.

> [!summary] 📍 Where it stands — 2026-12-02
> **Reading is ahead of the engine.** 33 suttas plus three MN 118 companions (commentary, sub-commentary, Pucchavissajjana) have study pages, 35 of them with hand-written Grammar and Notes checked by Minerva; four study clusters and a 12-topic grammar section are done. The engine (splitter, `pali.db`, the `pali` tutor command, flashcards) is next, and gets the next two weeks.
> **Waiting on you:** the MN 118 verdict and four product choices → **[[Your Part]]** · Is Obsidian enough? → **[[UX and Surfaces]]**
> → **[[Status]]** for the full checklist · **[[Progress Log]]** for what happened when
---

## 🧭 Start here
| Page | What it tells you |
|---|---|
| 🌱 **[[Pali NLP in Plain English]]** | **the on-ramp:** what NLP is, why Pāli, the benefits, a session step by step |
| 🙋 **[[Your Part]]** | what you need, what to do, and the decisions waiting on you |
| 🎨 **[[UX and Surfaces]]** | is Obsidian enough, or do we need an app? the options, scored |
| 🔬 **[[Research in Pali NLP]]** · 🧰 **[[Pali NLP Tools]]** | the landscape: the state of research, and the tools that already exist |
| 🧭 **[[Plan]]** | the plan: learning, tools, texts, translation, and who does what |
| 🎯 **[[How It Will Work]]** | what you'll be able to do, in plain words: the reading page, the tutor, the flashcards |
| 🧩 **[[Product]]** | what Roy will use and what it feels like: walk-throughs, mock-ups, open questions (draft) |
| 🏗️ **[[Design]]** | how it's built: sources, the database, the engine, the surfaces |
| ✅ **[[Status]]** | the checklist, phase by phase; nothing is ticked until it's verified |
| ⚖️ **[[Decisions]]** | every decision, dated, with who made it and why |
| 📓 **[[Progress Log]]** | a dated diary of the work |
| 📚 **[[Existing Pali Tools]]** · [[Pali Courses and Grammars]] · [[Untranslated CSCD Texts]] | Athena's surveys: tools, courses, the untranslated inventory |
| 📖 **[[How to Use]]** | the user guide, once there is something to use |
| ℹ️ **About This Vault** | who looks after it, and how it relates to the other vaults |

---

## 🆕 What's new
- **2026-12-02:** the on-ramp: [[Pali NLP in Plain English]], [[Research in Pali NLP]], [[Pali NLP Tools]]; plus [[Your Part]] and [[UX and Surfaces]]. Status and Plan brought up to date.
- **2026-11-28 → 29:** study pages v0.3 with hand-written Grammar and Notes; 33 suttas, four clusters, the MN 118 commentary and sub-commentary; the 12-topic grammar section; DPD 2026-11-24 adopted automatically.

## 🗺️ The system at a glance
```mermaid
flowchart LR
  SRC["📜 Sources<br/>Pāli + Sujato's English<br/>(SuttaCentral)<br/>DPD dictionary"] --> DB[("🗄️ pali.db<br/>words · splits · lemmas<br/>concordance · your known words")]
  DB --> ENG["⚙️ Engine<br/>split → parse → gloss"]
  ENG --> OBS["📖 Study pages<br/>in Tipitaka"]
  ENG --> TUT["💬 Tutor<br/>ask an AI assistant"]
  ENG --> SRS["🃏 Flashcards"]
  EVAL["🧪 Ratchet<br/>gold passages + tests"] -.checks every change.-> ENG
```

## 👥 Who does what
| Who | Role |
|---|---|
| **Roy** | decides scope; judges whether it actually helps; approves each phase |
| **Nemesis** | builds it: design, engine, database, pilot |
| **Galena** | coordinates; keeps DPD current; reports status from [[Status]] |
| **Minerva** | checks sources, grammar claims and licences |
| **Lilith** | attacks the parser: odd Unicode, adversarial sandhi, wrong output |
| **Serenity** | banners, diagrams, the README and the user guide |
| **Athena** | surveys existing Pāli tools so we don't rebuild them |
