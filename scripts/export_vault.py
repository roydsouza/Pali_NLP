#!/usr/bin/env python3
"""Export the Pali NLP Obsidian vault into content/ for the public Quartz site.

Usage: python3 scripts/export_vault.py [VAULT_DIR]

Everything is published except the vault's working files (its inbox, its drop
folder, its page for the AI assistants, the private repo's README). On the way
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
                 "Incoming", "Inbox.md", "About This Vault.md", "README.md"}
EXCLUDED_PAGES = ("Inbox", "About This Vault", "README")

FORBIDDEN = [r"obsidian://", r"\[\[(Inbox|About This Vault|README)\b", r"Incoming/", r"/Users/[A-Za-z]",
             r"\bSibyls?\b", r"\bSirens?\b", r"Megha", r"Memories", r"\bTika\b"]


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
    # obsidian:// links -> their label.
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
            text = transform(src.read_text(encoding="utf-8"))
            dst.write_text(unlink_missing(text, names), encoding="utf-8")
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
