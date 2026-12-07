# Pali NLP

The public, read-only notebook of the Pali NLP project: tools for learning Pāli and reading the Tipiṭaka closely.

**Read it at https://roydsouza.github.io/Pali_NLP/** · The engine: [roydsouza/pali-nlp](https://github.com/roydsouza/pali-nlp)

## How the site is made

- `content/` is an export of a private Obsidian notebook. Don't edit it by hand: run `python3 scripts/export_vault.py`, which copies the notebook, leaves out its working files and the project-tracking pages, turns links to unpublished notes into plain text, and refuses to export if any private reference slips through.
- `site/About.md` is the public About page.
- Built with [Quartz](https://quartz.jzhao.xyz/) v4.5.2 (MIT; see `LICENSE.txt`). Every push to `main` rebuilds and deploys through GitHub Actions.

To preview locally: `npm ci`, then `npx quartz build --serve` and open http://localhost:8080.

Notebook text: CC BY-NC-SA 4.0. Corrections are welcome as issues.
