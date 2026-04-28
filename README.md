# westmarch-library

Avrae alias pack for a single `!library` command that lets a character search for a random book, with rarity determined by luck and comprehension gated by Intelligence checks.

## Rules implemented

- **Luck roll (`1d20`) picks shelf rarity:**
  - 1–9: Common
  - 10–14: Uncommon
  - 15–19: Rare
  - 20: Ancient
- **Understanding DC by rarity:**
  - Common: 10
  - Uncommon: 14
  - Rare: 18
  - Ancient: 19
- **Understanding roll:**
  - Advantage if the character knows the book language
  - Disadvantage if they do not
  - Normal roll if text is in Common **or** `--comprehend` is used
- **Rare/Ancient commentary:**
  - Additional commentary check in a secondary language
  - Rare commentary DC = base DC + 1
  - Ancient commentary DC = base DC + 2
  - Failure can yield contradictory/misleading interpretation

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
