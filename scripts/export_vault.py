#!/usr/bin/env python3
"""Export the Pali NLP Obsidian vault into content/ for the public Quartz site.

Usage: python3 scripts/export_vault.py [VAULT_DIR]

Everything is published except the vault's working files (its inbox, its drop
folder, its page for the AI assistants, the private repo's README) and
the project-tracking pages (Status, Progress Log, Decisions, Your Part). On the way
out: the dashboard becomes the home page, the Directory breadcrumb is dropped,
obsidian:// links become plain text, and the Conclave's internal words for its
assistants become "AI assistant". The script refuses to publish if anything
private is left.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

DEFAULT_VAULT = Path.home() / "Library/Mobile Documents/iCloud~md~obsidian/Documents/Pali NLP"
HUB = "Pali NLP"
REPO = Path(__file__).resolve().parent.parent
CONTENT = REPO / "content"
PUBLIC_ABOUT = REPO / "site" / "About.md"

EXCLUDE_NAMES = {".git", ".obsidian", ".trash", ".coven-vault", ".gitignore", ".DS_Store",
                 "Incoming", "Inbox.md", "About This Vault.md", "README.md",
                 # Tracking pages stay private (Roy, 2026-12-06).
                 "Status.md", "Progress Log.md", "Decisions.md", "Your Part.md"}
EXCLUDED_PAGES = ("Inbox", "About This Vault", "README", "Status", "Progress Log", "Decisions", "Your Part")

FORBIDDEN = [r"obsidian://", r"\[\[(Inbox|About This Vault|README|Status|Progress Log|Decisions|Your Part)(\]|\||#)", r"Incoming/", r"/Users/[A-Za-z]",
             r"\bSibyls?\b", r"\bSirens?\b", r"Megha", r"Memories", r"\bTika\b"]


# Links into vaults that have public sites become links to those sites.
PUBLISHED = {
    "Armageddon": "https://roydsouza.github.io/armageddon/",
    "Biology": "https://roydsouza.github.io/biology/",
    "Buddhism": "https://roydsouza.github.io/Buddhism/",
    "Collatz": "https://roydsouza.github.io/collatz/",
    "DeFi": "https://roydsouza.github.io/DeFi/",
    "Gardening": "https://roydsouza.github.io/gardening/",
    "Pali NLP": "https://roydsouza.github.io/Pali_NLP/",
    "Recursive Self-Improvement": "https://roydsouza.github.io/Recursive_Self-Improvement/",
    "Tipitaka": "https://roydsouza.github.io/Tipitaka/",
}
# Pages in those sites that turned out not to be published (checked after each build): plain text instead.
UNPUBLISHED_LINKS: set[str] = set()

# Exact edits to the exported home page, after the link clean-up: remove the
# pointers to the private tracking pages. Each must apply exactly once.
HUB_EDITS = [
    (" Then **Your Part**: what's ready, what to do, and what's waiting on you.", ""),
    ("> **Waiting on you:** the MN 118 verdict and four product choices → **Your Part** · Is Obsidian enough? → **[[UX and Surfaces]]**\n"
     "> → **Status** for the full checklist · **Progress Log** for what happened when\n",
     "> **Is Obsidian enough?** → **[[UX and Surfaces]]**\n"),
    ("plus Your Part and [[UX and Surfaces]]. Status and Plan brought up to date.",
     "plus [[UX and Surfaces]]. Plan brought up to date."),
]
# Exact edits to other exported pages: (vault path, old, new). Each must apply exactly once.
PAGE_EDITS = [
    ("Pali NLP in Plain English.md", "→ The full list of what you need and what's waiting on you: **Your Part**\n", ""),
    ("Pali NLP in Plain English.md", "| [[Design]] → Status |", "| [[Design]] |"),
]
# "Start here" table rows naming a private page are dropped.
PRIVATE_ROW = re.compile(r"^\| \S+ \*\*(Your Part|Status|Decisions|Progress Log|About This Vault)\*\* \|.*\n", re.M)


def sibling_has(base: str, page: str) -> bool:
    """For a site built from a sibling repo here, check the page was exported; other sites are trusted."""
    site = base.rstrip("/").rsplit("/", 1)[-1]
    content = REPO.parent / site / "content"
    if not content.is_dir():
        return True
    return (content / f"{page}.md").is_file()


def published_link(m: re.Match) -> str:
    """[label](obsidian://open?vault=V&file=F) into a published vault -> its public page."""
    from urllib.parse import parse_qs, unquote
    q = parse_qs(m.group(2))
    vault, page = q.get("vault", [""])[0], q.get("file", [""])[0]
    base = PUBLISHED.get(vault)
    if not base:
        return m.group(0)
    if page == vault or not page:
        return f"[{m.group(1)}]({base})"
    slug = "/".join(part.replace(" ", "-") for part in unquote(page).split("/"))
    if f"{base}{slug}" in UNPUBLISHED_LINKS or not sibling_has(base, unquote(page)):
        return m.group(1)
    return f"[{m.group(1)}]({base}{slug})"


def excluded(rel: Path) -> bool:
    return any(part in EXCLUDE_NAMES for part in rel.parts)


def unlink_missing(text: str, names: set[str]) -> str:
    """[[Page]] / [[Page|label]] whose page isn't published (e.g. it lives in
    another vault) -> plain text. Embeds (![[...]]) are left alone."""
    def repl(m: re.Match) -> str:
        target, label = m.group(1), m.group(2)
        page = target.split("#", 1)[0].strip()
        if not page or Path(page).name in names or page in names:
            return m.group(0)
        return label or Path(page).name
    return re.sub(r"(?<!!)\[\[([^]|]+)(?:\|([^]]+))?\]\]", repl, text)


def transform(text: str) -> str:
    # Directory breadcrumb (vault navigation only).
    text = re.sub(r"^📚 \[Directory ↗\]\(obsidian://[^)]*\) › [^\n]*\n\n?", "", text, flags=re.M)
    # Links into published vaults -> their public pages.
    text = re.sub(r"\[([^\]]+)\]\(obsidian://open\?([^)]*)\)", published_link, text)
    # Other obsidian:// links -> their label.
    text = re.sub(r"\[([^\]]+)\]\(obsidian://[^)]*\)", r"\1", text)
    # Links to unpublished pages -> their label (or page name).
    pages = "|".join(map(re.escape, EXCLUDED_PAGES))
    text = re.sub(rf"\[\[(?:{pages})(?:#[^]|]*)?\|([^]]+)\]\]", r"\1", text)
    text = re.sub(rf"\[\[({pages})(?:#[^]|]*)?\]\]", r"\1", text)
    # Internal names for the assistants.
    text = re.sub(r"\b([Aa]) (Sibyl|Siren)\b",
                  lambda m: ("An" if m.group(1) == "A" else "an") + " AI assistant", text)
    text = re.sub(r"\b(Sibyl|Siren)s\b", "AI assistants", text)
    text = re.sub(r"\b(Sibyl|Siren)\b", "AI assistant", text)
    # The dashboard is the home page.
    text = re.sub(rf"\[\[{re.escape(HUB)}(#[^]|]*)?\|", r"[[index\1|", text)
    text = text.replace(f"[[{HUB}]]", f"[[index|{HUB}]]")
    return text


def main() -> int:
    vault = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else DEFAULT_VAULT
    if not (vault / f"{HUB}.md").is_file():
        sys.exit(f"not the {HUB} vault: {vault}")
    if CONTENT.exists():
        shutil.rmtree(CONTENT)
    CONTENT.mkdir()
    names = {p.stem for p in vault.rglob("*.md") if not excluded(p.relative_to(vault))}
    names |= {p.name for p in vault.rglob("*") if p.is_file() and p.suffix != ".md"}
    names |= {"index", "About"}
    copied = 0
    for src in sorted(vault.rglob("*")):
        rel = src.relative_to(vault)
        if src.is_dir() or excluded(rel):
            continue
        dst = CONTENT / ("index.md" if rel == Path(f"{HUB}.md") else rel)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix == ".md":
            text = unlink_missing(transform(src.read_text(encoding="utf-8")), names)
            if rel == Path(f"{HUB}.md"):
                for a, b in HUB_EDITS:
                    if text.count(a) != 1:
                        sys.exit(f"home-page edit no longer matches, update the script: {a[:60]!r}")
                    text = text.replace(a, b)
                text, n = PRIVATE_ROW.subn("", text)
                if n != 5:
                    sys.exit(f"expected 5 private rows on the home page, found {n}; update the script")
            for path, a, b in PAGE_EDITS:
                if rel == Path(path):
                    if text.count(a) != 1:
                        sys.exit(f"edit to {path} no longer matches, update the script: {a[:60]!r}")
                    text = text.replace(a, b)
            dst.write_text(text, encoding="utf-8")
        else:
            shutil.copy2(src, dst)
        copied += 1
    shutil.copy2(PUBLIC_ABOUT, CONTENT / "About.md")

    problems = []
    for page in CONTENT.rglob("*.md"):
        text = page.read_text(encoding="utf-8")
        for pattern in FORBIDDEN:
            for m in re.finditer(pattern, text):
                line = text.count("\n", 0, m.start()) + 1
                problems.append(f"{page.relative_to(CONTENT)}:{line}: {pattern}")
    if problems:
        print("refusing to publish; private references found:", *problems, sep="\n  ")
        shutil.rmtree(CONTENT)
        CONTENT.mkdir()
        return 1
    print(f"exported {copied} files from {vault.name} plus About.md into content/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
