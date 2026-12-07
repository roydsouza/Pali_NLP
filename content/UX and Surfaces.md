---
title: UX and Surfaces
type: evaluation
status: draft for Roy's decision (Galena, 2026-12-02; Nemesis to review)
updated: 2026-12-02
---

[[index|Pali NLP]] › UX and Surfaces

# 🎨 UX and Surfaces: is Obsidian enough, or do we need an app?

> [!abstract] In brief
> **For reading and studying, Obsidian plus DPD's own apps is enough, and it costs nothing to keep.** It starts to strain in three places: switching reading modes and marking words known (today an AI assistant must regenerate the page), live "where else does this occur?" look-ups, and the **translation workstation**, where you edit line by line beside the commentary, the sutta and the concordance. **Recommendation:** don't build an app now. Build the **engine** first (`pali.db` plus a `pali` command that returns structured data), because every possible interface needs it. Then, at Phase 3, try two cheap prototypes on one MN 118 sub-commentary section, an Obsidian plugin and a small local web page, and choose by using them.

---

## 🪑 1. What you'll actually do, and where it happens today

| Activity | How often | Today | Friction |
|---|---|---|---|
| 📖 Read a study page | daily | Obsidian, Tipitaka vault | 🟢 low. Pages are long (MN 118: 1,185 word notes), but the tables fold away |
| 🔎 Look up a word | many times a session | Ctrl-Cmd-D (DPD in Apple Dictionary), GoldenDict-ng | 🟢 low. This is the "hover any word" wish, answered by DPD's own apps (your decision, 2026-11-27) |
| 🧠 Mark a word known | several a session | edit Known Words, then ask for a regenerate | 🟡 medium. Two steps and an AI assistant, for a one-click job |
| 🎚️ Switch reading mode (Pāli only · hints · full) | per sutta | ask an AI assistant to regenerate | 🟡 medium. Should be a toggle |
| 🔍 "Where else does this occur?" | often, once it exists | not built | 🔴 needs live queries; a static page can't run them |
| 🃏 Daily cards | daily | not built | depends on your answer in [[Your Part]] |
| ✍️ Translate a sub-commentary line | the end goal | not built | 🔴 line-by-line editing with tools beside each line; Markdown tables are awkward for this |

## 🧩 2. The options

| Option | What it is | Good at | Weak at | Cost (🔮) |
|---|---|---|---|---|
| **A · Obsidian + DPD apps** (today) | Generated Markdown pages; DPD in system dictionaries | Reading, studying, linking, your existing vaults | Toggles, live queries, editing aligned rows | none |
| **B · An Obsidian plugin** | A small TypeScript add-on that asks the local engine | Buttons for modes and Known Words, a concordance side panel, all inside the vault | Plugin APIs change; desktop only; another codebase to maintain | moderate: weeks |
| **C · A local web page** | A tiny localhost app over `pali.db`; writes finished translations back to the vault as Markdown | The translation workstation: aligned panes, per-line status, fast queries | A second place to work; must keep the vault the source of truth | moderate: weeks |
| **D · A desktop app** | A packaged Mac app (e.g. Tauri) | Polish, offline packaging, sharing with others | Most code, least reuse; nothing yet needs it | high: months |
| **E · Adopt Simsapa** | Use Simsapa's reader and its CLI and localhost API | Declension-aware search exists today | Its data and design, not ours; no Known Words or notes | low to try; see [[Pali NLP Tools]] |

## ⚖️ 3. Scored against what matters (🔮 Galena's draft scores)

| Criterion (weight) | A · Obsidian | B · Plugin | C · Local web | D · Desktop |
|---|:-:|:-:|:-:|:-:|
| Fits how you already work (3) | 5 | 5 | 3 | 2 |
| Reading and study (3) | 4 | 5 | 4 | 4 |
| Live concordance (2) | 1 | 4 | 5 | 5 |
| Translation workstation (3) | 2 | 3 | 5 | 5 |
| Cost to build and keep (2) | 5 | 3 | 3 | 1 |
| Robustness: nothing brittle (your 11-27 rule) (2) | 5 | 3 | 4 | 3 |
| **Weighted total (of 75)** | **55** | **59** | **60** | **51** |

**What the scores say:** A is excellent for reading and weak only for translation. B and C are close, and they're good at *different* things: B for study, C for translation. That's why the recommendation is to prototype both on the same small text rather than choose on paper.

## 🏗️ 4. The architecture that keeps every option open

```mermaid
flowchart LR
  SRC["📜 Pinned sources<br/>DPD · bilara · CSCD"] --> DB[("🗄️ pali.db<br/>rebuildable cache")]
  DB --> CLI["⚙️ pali command<br/>JSON out · cites or<br/>says 'not found'"]
  CLI --> A["A · study pages<br/>(Markdown)"]
  CLI --> T["💬 AI assistant tutor"]
  CLI -.-> B["B · plugin"]
  CLI -.-> C["C · local web"]
```

**The one decision that matters now:** the engine talks in **structured data (JSON)** with the honesty rules built in (every answer cites its source; unknown means "not found"). Study pages, the tutor, a plugin or a web page are then just different faces on the same engine, and choosing one later costs no rewrite. → [[Design]] (Nemesis is adding this contract)

## 🧪 5. How we'll decide (the Phase 3 test)

1. **Build the engine** ([[Status]] Phase 2): fix the 3 failing tests → wrap and score the splitter → `pali.db` → the `pali` command.
2. **Two prototypes, one text:** the first section of the MN 118 sub-commentary, in B (plugin side panel) and C (local web page). Each about a week of work, no polish.
3. **You use both** for one session each, and answer: Which felt like reading? Which felt like translating? Which would you open tomorrow?
4. **Keep the winner, delete the other.** Obsidian (A) stays the home for reading either way.

## ❓ 6. Your call

Agree with "engine first, prototype at Phase 3"? It's item 5 in the [[Your Part]] decision queue.

Related: [[Product]] · [[Design]] · [[Your Part]] · [[Pali NLP Tools]] · [[Decisions]]
