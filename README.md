# westmarch-library

Avrae alias pack for a single `!library` command that picks a random book based on a luck roll, then resolves understanding with Intelligence checks.

## Core behavior

- `!library` always rolls **1d20 luck**, then picks a random book from that rarity shelf.
- Shelf by luck roll:
  - 1–9: Common
  - 10–14: Uncommon
  - 15–19: Rare
  - 20: Ancient
- Understanding DC by rarity:
  - Common: 10
  - Uncommon: 14
  - Rare: 18
  - Ancient: 19

## Language and understanding rules

- Advantage if the character knows the book language.
- Disadvantage if they do not.
- Normal roll if text is in Common or when `--comprehend` (or `-c`) is used.
- Rare/Ancient books can include commentary in another language:
  - Rare commentary DC = base DC + 1
  - Ancient commentary DC = base DC + 2
  - Failure can produce unreliable interpretation.

## Usage

- `!library`
  - Search with normal random selection.
- `!library <keyword>`
  - Filter books by title keyword before random selection.
- `!library --comprehend`
  - Treat language checks as normal (no adv/disadv) for text and commentary.
- `!library <keyword> --comprehend`
  - Combine both behaviors.

## Files

- `library.py` — alias logic (`drac2` script)
- `library data` — pipe-delimited table for the GVAR-backed book list
- `manifest.json` — alias metadata
