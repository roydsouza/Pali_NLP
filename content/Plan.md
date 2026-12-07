---
title: Plan
type: plan
status: active — set by Roy, 2026-11-27
updated: 2026-12-02
---

[[index|Pali NLP]] › Plan

# 🧭 Plan: from learning Pāli to translating the untranslated

*Roy, 2026-11-27: "focus on the Pali NLP and Pali learning, so that once I master sufficient Pali and have the right tools, we can jointly use it to do the translation of the texts that have not been translated." Pāli comes first; importing texts serves it.*

**The goal.** Roy reads Pāli well, with tools that split, parse, gloss and cross-reference every word. Then Roy and the Coven translate texts that have no public English translation, starting with the commentaries on suttas he already knows.

## The four tracks, in priority order

![Four Tracks Diagram](assets/plan-four-tracks.svg)

### A · Learning Pāli (Roy) — first
| # | Step | Who | Done when |
|---|---|---|---|
| A1 ◐ | Roy reads the MN 118 study page and says what helps and what doesn't | Roy | His verdict is in [[Decisions]] (*partly, 11-27 evening; the seven questions are on [[Your Part]]*) |
| A2 ✅ | Review and merge the `pali-study` code (branch `study-v0`) | Minerva, Lilith review; Galena merges; Nemesis owns it after | On `main`, tests pass |
| A3 ✅ | A course spine: a survey of freely usable Pāli courses and grammars, then one recommended sequence keyed to the Tipitaka vault's tutorials and graded reader | Athena surveys; Minerva checks licences; Roy picks | A **Pāli Course** page in Tipitaka |
| A4 | Flashcards from what Roy actually reads: words from his study pages not yet in Known Words, spaced repetition | Nemesis | Roy reviews cards daily from one command |
| A5 | The tutor: `pali` CLI the AI assistants call ("what is this form?", "where else does this occur?"), answering only with DPD and text citations | Nemesis builds; Lilith attacks | Any AI assistant can tutor from it |
| A7 ✅ | **A Pāli grammar study section** in Tipitaka › study › Grammar: one page per topic (sounds, nouns, verbs, participles, compounds, sandhi, syntax), each with the clearest explanation from the sources, paradigm tables, and examples from suttas Roy reads; distilled from the Yuttadhammo course textbook and Roy's Pāli books (Google Drive), in our own words, sources cited | Galena plans and drafts; Athena surveys the books; Minerva checks the grammar; Nemesis links it to the study pages | Roy finds a topic, understands it, and sees it in his sutta |
| A6 | A weekly rhythm: one sutta a week, a study page, questions answered | Roy, with Nemesis tutoring | A reading log in Tipitaka |

### B · The NLP tools — alongside A
| # | Step | Who |
|---|---|---|
| B1 | Finish the [[Design]] and get it reviewed (Lilith: parser attack surface; Minerva: sources and licences) | Nemesis |
| B2 | `pali.db`, built from pinned sources: SuttaCentral's Pāli and Sujato's English, DPD, and the full Chaṭṭha Saṅgāyana (CSCD) text | Nemesis; Galena pins the sources |
| B3 | The sandhi pilot: gold passages for MN 10, MN 118 and SN 56.11; the DPD splitter scored against them | Nemesis; Minerva checks the gold |
| B4 | A concordance and parallel-passage finder over the whole canon *and commentaries*: a commentary often quotes or paraphrases a sutta we already have in English, which is the biggest single help to a translator | Nemesis |
| B5 | A commentary aligner: link each commented-on word (the *lemma* of the commentary) to its line in the root text | Nemesis |
| B6 | README and developer docs; a diagram of the plan | Serenity |

### C · The texts in place (Pāḷi from CSCD) — serves A, B and D
Source: the Vipassana Research Institute's CSCD edition (the same source as the commentaries already in the vault), pinned locally under `~/.local/share/pali-nlp/`, not in the vault.
| Order | What | Why this order |
|---|---|---|
| C1 | Pin the full CSCD corpus locally; licence note by Minerva | Everything else reads from it |
| C2 | Commentary and sub-commentary for **all of DN and MN** | Roy reads these first; the commentary is the first translation target |
| C3 | Commentaries on SN and AN; Thag and Thig (Paramatthadīpanī) | The rest of the suttas he reads |
| C4 | The Vinaya: Suttavibhaṅga, Khandhaka, Parivāra (Pāḷi, with Brahmali's English from SuttaCentral where it exists) | Complete the three baskets |
| C5 | The seven Abhidhamma books and their commentaries | Last: heaviest and least needed for reading suttas |

After each import, **Samira audits it** (links, breadcrumbs, front matter) and the counts on the Tipitaka hub are updated.

### D · Translation — when Roy is ready
| # | Step | Who |
|---|---|---|
| D1 | An inventory: which texts in CSCD have no public English translation, and which are under copyright | Athena surveys; Minerva verifies |
| D2 | The workflow: segment-aligned like SuttaCentral; a tool-glossed draft; Roy decides each line; Minerva checks grammar; Lilith hunts for errors; a licence Roy chooses | Galena drafts; Coven reviews |
| D3 | The pilot: the sub-commentary (ṭīkā) on MN 118, which has no English translation that we know of. Short, on a sutta Roy knows, with its commentary and its tools in place | Roy and the Coven |

## Who does what
| Member | This plan |
|---|---|
| **Roy** | Reads, judges, decides; the translator of record |
| **Nemesis** | Builds and owns the engine, `pali.db`, flashcards, tutor; caretaker of this vault |
| **Galena** | Coordinates; pins sources; merges after review; imports (C); reports in [[Status]] |
| **Minerva** | Code correctness, grammar, sources and licences |
| **Lilith** | Attacks the code and the parser; error-hunts translations |
| **Serenity** | README, docs, diagrams, banners |
| **Athena** | Surveys: existing tools, courses, the untranslated inventory |
| **Samira** | Local and quick: audits after each import, counts, DPD lookups for Roy |

## Order of work from 2026-12-02

> [!abstract] Where we are
> Track A ran ahead: 36 study pages with Grammar and Notes, four clusters, the grammar section. Track B (the engine) hasn't moved since the gold fixtures. The next two weeks rebalance toward B.

1. **Roy:** the decision queue on [[Your Part]], starting with the MN 118 verdict.
2. **Nemesis:** fix the 3 failing tests → wrap and score the DPD splitter (B3) → `pali.db` (B2) → the `pali` command with JSON output (A5), per [[UX and Surfaces]].
3. **Nemesis:** a [[Design]] revision covering what's real now: notes files, commentary pages, clusters, the engine's JSON contract.
4. **Galena:** report progress here at the 12-04 model-routing review (below, kept for the record).

## Order of work, the next two weeks (as set 2026-11-27)
1. A1 (Roy) and A2 (reviews), now.
2. B1 design, A3 course survey, C1 sources, all in parallel.
3. C2 (DN and MN commentaries) while B2 and B3 are built.
4. On 12-04, with the model-routing review, Galena reports progress here.
