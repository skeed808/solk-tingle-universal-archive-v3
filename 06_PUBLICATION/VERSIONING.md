# Versioning

The archive uses numbered working releases. Canonical vocabulary and compound data are stored in JSON. Generated views, including the Quick Start, should be reproducible from those sources with `scripts/generate_dictionary_views.py`. Preserve prior releases as historical snapshots; do not silently overwrite history. `06_PUBLICATION/CHANGELOG.md` records every release in detail.

## How numbers are chosen

- **Minor version (0.x.0):** new grammar, new vocabulary, or a change to what the language can express.
- **Patch version (0.x.y):** corrections, clarifications and wording fixes that don't change the approved language.
- Nothing becomes canon without Deeks's explicit approval. Proposals are drafted by Mote (Claude) and reviewed by Minx (ChatGPT) before Deeks decides.

## Releases so far

| Version | What it added |
|---|---|
| 0.3 | Structural and documentation revision |
| 0.4 | The first approved working grammar, and 12 new words |
| 0.5 | Fixes from the first grammar evaluation; pronunciation of older words (0.5.1); Torrin respelled Torvel (0.5.2); the Quick Start (0.5.3); conversation conventions (0.5.6 to 0.5.8) |
| 0.6 | X is Y, five new action uses, doubling, "associated with" (writing only); group units and naming people (0.6.1) |
| 0.7 | Question words `vo` (who, what, when) and `sev` (why) |
| 0.8 | Linking words `tem` (because) and `yar` (but), and `neth tem`; Quick Start wording fix (0.8.1) |
| 0.9 | Hard feelings: Tholl, Brint, Gurr and Anwel; documentation consistency fixes (0.9.1); licensing decided (0.9.2) |
| 0.10 | First everyday words: Pellan, Sovan, Nurrel, Welm, Lael and Nox; Ammet and Dessen held for the place slot; Domra for home (0.10.1) |
| 0.11 | The place slot: `ad` (at) and `ad vo` (where); Ammet and Dessen established |
