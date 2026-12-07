---
title: Status
type: status
updated: 2026-12-02
---

[[index|Pali NLP]] › Status

![[Status Banner.jpg]]

# ✅ Status

*The contract between the Coven and Roy. A box is ticked only when the work is **verified**, and the evidence is linked in the [[Progress Log]].*

> [!abstract] In brief (2026-12-02)
> **Reading is well ahead of the engine.** 33 suttas and three MN 118 companion pages have study pages, most with hand-written Grammar and Notes checked by Minerva, grouped in four clusters; the 12-topic grammar section is done. The **engine** (splitter, `pali.db`, the `pali` tutor command, flashcards) hasn't started beyond the gold fixtures. Next: fix 3 failing tests → wrap and score the splitter → `pali.db` → `pali` CLI. Your open decisions are on [[Your Part]].

> [!tip] 2026-11-27: Roy set the priority on learning Pāli, then translation. The tracks and owners are in [[Plan]]; this checklist follows them.

## Phase 0 · Set up — *done*
- [x] Proposal reviewed by Galena, Lilith, Minerva and Serenity; approved by Roy with revisions (2026-10-29)
- [x] Revision brief sent to Nemesis (2026-10-29)
- [x] This vault created, with its dashboard (2026-10-29)
- [x] Dashboard banner and Directory card (Serenity, 2026-10-29)
- [x] Clearance ratified by Roy: Nemesis caretaker of this vault, and full read/write in Tipitaka (2026-10-29)
- [x] Vault registered and the clearance in force (in `vaults.json`; checked by Galena, 2026-11-27)
- [x] Pipeline's own copy of DPD at the 2026-10-26 release, with 89,763 headwords and 852,425 split forms, at `~/.local/share/pali-nlp/dpd/current` (Galena, 2026-10-29)
- [x] Monthly update check: `~/.local/share/pali-nlp/bin/dpd-update`, run by launchd on the 28th at 03:15. A new release is adopted only if it doesn't shrink; tested on the up-to-date path, while the adopt path waits for the next real release (Galena, 2026-10-29)
- [x] **Adopt path proven:** on 2026-11-28 at 03:15 the updater adopted DPD release 2026-11-24 by itself (`dpd/current` → `2026-11-24`); study pages since are generated from DPD v0.4.20261124 (checked by Galena, 2026-12-02)
- [x] Full CSCD text pinned for the pipeline: 2,919 files, mirror revision f588771, at `~/.local/share/pali-nlp/cscd/` (plan C1; licence check with Minerva) (Galena, 2026-11-27)
- [x] Design drafted (Nemesis, e7a1783, 2026-11-27), then reviewed: Lilith PASS (`3ce4838`), Minerva PASS (`a7f52ee`); rev 4 (`a7f52ee`→this commit) applies their alignments verbatim (2026-11-27)
- [x] Design reviewed (Lilith, Minerva; asked 2026-11-27)
- [x] bilara-data pinned: revision 1916f65, Pāli root plus Sujato's and Brahmali's English, at `~/.local/share/pali-nlp/bilara/` (Galena, 2026-11-27)
- [x] Repository README and developer docs (Serenity; merged to `main` `ca3e410`, 2026-11-27)
- [x] Athena's survey of existing Pāli tools: [[Surveys/Existing Pali Tools]] (2026-11-27)
- [x] Folded into the design (Nemesis; use-or-build verdict, `598b37e`, 2026-11-27)

## Phase 1 · Sandhi pilot — *fixtures in; splitter not started (as of 2026-12-02)*
- [x] Gold passages assembled for MN 10, MN 118 and SN 56.11 (fixtures + generator + scorer in `tests/gold/`, merged to `main` `b3d473b` after Lilith's and Minerva's passes, 2026-11-27)
- [ ] DPD splitter wrapped, with the over-splitting filter
- [ ] Splitter scored against the gold passages; results in the Progress Log
- [ ] Lilith's attack pass on the parser

## Phase 2 · Study pages and tutor — *study pages v0.3 in daily use; engine not started*
- [x] **v0 study pages:** `pali-study <sutta>` writes `Tipitaka/study/<ID> Study.md`, with DPD grammar and meanings, DPD splits, Sujato's English, and known words skipped. MN 10, MN 118 and SN 56.11 generated. 5 tests; branch `study-v0` in `~/pali-nlp`, not yet pushed (Galena, 2026-10-29)
- [ ] Nemesis's standing rule: "study <sutta>" → run `pali-study`, link the page, tutor from it
- [x] Reviewed and merged: Lilith blocked (input handling) and Minerva blocked (hidden splits); 4 fix commits, both passed 8924beb; `main` fast-forwarded and the three study pages regenerated (2026-11-27)
- [x] **Study pages v0.2 → v0.3 on `main`** (2026-11-28, `d32f4a4`…`8281b72`): per-line **Grammar** and **Notes** from a hand-written notes file (`study/notes/<ID> Notes.md`), shown at every occurrence of the line and kept on regeneration; `--source/--page/--dir` for **commentary pages**; banners and up/down links. Lilith's three cuts and Minerva's fix applied
- [x] **33 sutta study pages + 3 MN 118 companions** (commentary, sub-commentary, Pucchavissajjana); 35 of the 36 have Grammar and Notes (SN 56.11 not yet), each Minerva PASS before landing; 21 earlier pages regenerated with v0.2 (Tipitaka, 2026-11-28 → 11-29)
- [x] **Four study clusters** complete: Meditation (14 suttas), Dependent Origination (7), Not-self and the Aggregates (5), the Six Senses (6) (Tipitaka › study › Clusters, 2026-11-28)
- [x] **Translation Notes** page, four notes relabelled with literal renderings (Roy: yes; Minerva PASS; 2026-11-28)
- [ ] Fix the 3 failing `tests/test_writer.py` tests (vocab-block sentinel; failing on `main` too, found 2026-11-27; **still failing 2026-12-02**: 46 pass, 3 fail)
- [ ] Nemesis reviews and owns the v0 code
- [ ] `pali.db` built from the pinned sources
- [ ] The `pali` CLI the AI assistants call for tutoring, answering with citations
- [x] Known-words list (`Tipitaka/study/Known Words.md`), so annotations thin out
- [ ] Roy reads the three pilot suttas and judges whether it helps (*partly:* Roy read MN 118 on 11-27 and decided on DPD's apps and a grammar section; the seven verdict questions are item 1 on [[Your Part]])

## Plan A7 · Grammar study section — *done*
- [x] Tipitaka › study › Grammar: index plus **12 topic pages** (sounds and spelling → sentence patterns), each checked by Minerva and linked from the Tipitaka dashboard (2026-11-27 → 11-28)

## On-ramp and UX (2026-12-02)
- [x] [[Pali NLP in Plain English]] (primer), [[Research in Pali NLP]], [[Pali NLP Tools]], [[Your Part]], [[UX and Surfaces]] (Galena; Nemesis's caretaker read pending)
- [ ] Roy's decision: engine first, prototype plugin vs local web page at Phase 3 ([[UX and Surfaces]])

## Phase 3 · Across the canon — *later*
- [ ] Concordance over the whole Sutta Piṭaka
- [ ] Study pages for any sutta, on request
- [ ] Optional: an Obsidian hover/click plugin
