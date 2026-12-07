---
title: Product
type: product
status: draft 2 — Galena's draft 1 with Nemesis's design pass; Serenity mocks up; Lilith and Minerva review; Roy decides
updated: 2026-11-27
---

[[index|Pali NLP]] › Product

# 🧩 Product: what Roy will use, and what it feels like

*Roy, 2026-11-27: "Should we focus a bit on the UX, the usability and the functionality of the end product to make sure we are on the right path?" Yes. This page describes the finished product from the reader's chair. [[Design]] says how it is built; [[Plan]] says in what order; this page says **what it is for and what it looks like**. It grows out of [[How It Will Work]] (2026-10-29).*

> [!warning] Draft 2 — nothing here is decided
> The walk-throughs and mock-ups are proposals. The **open questions** at the end are Roy's to answer, and his MN 118 verdict comes first: it tells us whether the study page, the centre of everything below, actually helps.

## The idea in one line
**Read a sutta in Pāli with everything a teacher would tell you about each word one glance away; keep the words you meet; and later, translate an untranslated commentary line by line with the same tools.** No new app: the Obsidian vaults, the AI assistants, and a daily review.

## Who and when
| Moment | Where Roy is | What the product gives him |
|---|---|---|
| Reading a sutta (most days) | Obsidian, Tipitaka vault | A study page: Pāli, English, and each word explained |
| A question about a word | An AI assistant's window | An answer from the dictionary and the texts, with citations |
| 10 minutes of review | Obsidian (or a cards app — open question) | Cards for words he has actually met, most useful first |
| Translating (later) | Obsidian, a translation page | The commentary line, its sutta line, every word glossed, past uses of each phrase, a draft he accepts or rewrites |

## Walk-through 1 · A reading session (works today in v0, to be improved)
1. Roy opens **MN 118 Study** (Tipitaka › study). The opening line:
   > **ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati…**
   > *At one time the Buddha was staying near Sāvatthī…*
2. He tries the Pāli first, then opens **Words** under the line when stuck.
3. A word he now knows goes into **Known Words**; next time the page is regenerated it no longer explains that word.
4. A puzzle (*why -smiṃ here?*) goes to an AI assistant: "what is *lokasmiṃ*?"

**Proposed improvements, to test against Roy's verdict:**
- **Less clutter.** Today each line has a table of every word (words in Known Words skipped), with up to three grammar readings each and a *(+N)* for the rest — 1,185 word notes on MN 118. Proposal: show only the reading that fits the sentence once the parser can choose (Phase 1), and hide words that are *easy* for Roy's level.
- **How "hide easy words" would work.** Two signals, in order. *(1)* **Known Words** — Roy's own list, and the only hide-rule active in v0 (the page already thins as he learns). *(2)* **A frequency band** — the pipeline already ranks every Pāli word by canon frequency; a form whose dictionary form sits in the top band (say the 100 most frequent canon words — the *ti, ca, hoti, bhagavā*-class) counts as easy too, because Roy meets it constantly. Inflected forms are reduced to their dictionary form before the comparison, so hiding one form hides its family. The page keeps a one-line count of what was hidden, and hiding is regeneration, not deletion — "show everything" is a mode switch away; nothing is ever lost. Start conservative: Known Words alone in v0; add the band only after Roy's verdict on the full page.
- **Reading modes** are regeneration options of `pali-study <sutta>`, not separate files and not a new app: **Pāli only** (the Pāli line alone; English folded away to open when ready, no Words tables — test yourself), **Pāli + hints** (easy words hidden by the rule above, everything else explained), **full** (today's page). The page's front matter records its mode, so regenerating keeps the reader's choice, and a sutta can sit at *full* until Roy says it helps, then drop to *hints*.
- **Each word a link** to "where else it occurs", once the concordance exists.

![MN 118 Three Reading Modes](assets/mockup-reading-modes.svg)

## Walk-through 2 · Asking the tutor (partly works today)
> **Roy:** what is *upaṭṭhitāssa*?
> **AI assistant:** DPD splits it four ways: *upaṭṭhita / upaṭṭhito / upaṭṭhitā / upaṭṭhitaṃ + assa*. In MN 118 it reads "*upaṭṭhitāssa tasmiṁ samaye sati hoti asammuṭṭhā*", so *upaṭṭhitā* (feminine, agreeing with *sati*) + *assa*. *Which* *assa* (the pronoun, DPD lemma *ima*, "to/for him", or the optative of *atthi*) is a grammar question the dictionary alone doesn't settle; the tutor says so and shows both. Sources: DPD v0.4.20261026; MN 118, the line above.

*(This example is real: the dictionary gives the splits but no grammar for the joined form. It is exactly the kind of word the parser in Phase 1 must handle honestly.)*

Rules already in the design: every answer cites the dictionary entry and the line; a word the dictionary doesn't know gets "not found", never a guess; and the tutor may speak only what the CLI printed — no meanings from model memory. Samira already answers plain look-ups straight from DPD (merged today); a planned `pali` command (`study`, `gloss`, `occur`, `quiz`, `known add`; **not built yet**, Phase 2 — today only `pali-study` and the older `pali-grade`, `pali-vocab`, `pali-write`, `pali-srs` exist) will make this work for every AI assistant. Note: today's study page prints DPD's first split for *upaṭṭhitāssa* (*upaṭṭhita + assa*); the context reading above is what the tutor and the Phase 1 parser should give.

![Tutor Answer and Not Found](assets/mockup-tutor.svg)

## Walk-through 3 · Ten minutes of cards (not built yet)
Each day: about 20 cards, from words in the suttas Roy has read that are not yet in Known Words, ordered by how often they occur in the canon. Front: the word **in its sentence** from the sutta he read. Back: dictionary form, grammar in that sentence, meaning, the English line. "Know it" adds it to Known Words.

![Daily Flashcard Front and Back](assets/mockup-flashcard.svg)

## Walk-through 4 · Translating a ṭīkā line (the end goal; not designed yet)
The pilot text is the sub-commentary on MN 118 (plan D3). A **translation page** per section, one row per line:

| Ṭīkā line (Pāli) | What it comments on | Tools | Roy's English |
|---|---|---|---|
| the line, each word glossed with its citation | the commentary line it explains and the sutta line under it, with Sujato's English — linked by the aligner (exact quotation match first; frequency-assisted only where the quote breaks, scored on checked samples) | • every other place the phrase occurs (the concordance), each with any existing English beside it; • a tool-glossed draft of the line, readable but marked machine-made; • one click to any DPD entry behind a gloss | his translation; status: draft / checked / final |

Then: Minerva checks grammar, Lilith hunts errors, Roy decides each line; the finished text is published under a licence Roy chooses (and only where the CSCD source terms allow — a cautious project limit, not a licence grant; written permission pending before anything wider).

![Translation Page Row](assets/mockup-translation-row.svg)

## What Roy can do, phase by phase
| Phase | Roy can… | State |
|---|---|---|
| Now (v0) | read MN 10, MN 118, SN 56.11 with every word explained; keep Known Words; ask Samira for a word | working |
| Phase 1 · splitting and parsing | see only the reading that fits the sentence; trust the splits | fixtures merged; splitter next |
| Phase 2 · tutor, cards, database | ask any AI assistant about any form with citations; review daily cards; study pages for any sutta | not started |
| Phase 3 · canon and commentaries | click a word to see every occurrence, in suttas and commentaries; see which sutta line a commentary explains | not started |
| Phase 4 · translation | translate the MN 118 ṭīkā on a translation page with the tools beside each line | not designed |

## How we will know it is right
- Roy reads a week's sutta with the study page and says the page **helped** more than it **got in the way**.
- Roy's Known Words grows each week, and the cards come from text he actually read.
- No answer from the tools is wrong without saying so (the "not found" rule holds).
- The first ṭīkā section is translated, and Roy would sign it.

## Open questions for Roy
1. **The MN 118 verdict** (below) — first and most important.
2. **Where to read:** Obsidian pages only, or also a hover/click plugin in Obsidian, or a small separate reading app?
3. **Cards:** inside Obsidian (a plugin such as Spaced Repetition), or an app like Anki on the phone?
4. **How much help in translation:** a tool-glossed draft for every line, or only the word glosses and parallels, with Roy writing every sentence himself?
5. **Pace:** one sutta a week — the right rhythm?

## 📋 Roy's MN 118 verdict — what to evaluate
Read the opening and the first tetrad (the first four steps of breathing), about 20 lines, in **Tipitaka › study › MN 118 Study**. Then note, in a sentence each:
1. **Could you follow the Pāli** with the page's help? Where did you get stuck?
2. **The Words tables:** useful, too much, or too little? Did the "up to three readings" help or confuse?
3. **The splits:** where shown, did they make sense?
4. **The English line:** read before, after, or not at all?
5. **Missing:** anything you wanted to know that the page didn't tell you (stem, verb root, why this case, other occurrences)?
6. **Known Words:** did you add any? Was it easy?
7. **Overall:** keep this format and improve it, or change it substantially?

Tell any AI assistant; it goes into [[Decisions]].
