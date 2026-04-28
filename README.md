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
  - Random book by luck (default behavior).
- `!library <keyword>`
  - Filters by title keyword, then random from filtered results.
- `!library --comprehend`
  - Forces normal roll for language handling.
- `!library --local`
  - Uses built-in local table instead of gvar (test/debug mode).

## GVAR setup

- The alias looks for book data in gvar id set in `library.py`.
- Use `gvar/library_books.gvar` as the content for that gvar.
- If gvar is empty/missing, the alias automatically falls back to built-in local data, so `!library` still works.

## Files

- `library.py` — alias logic (`drac2`)
- `library data` — canonical book table
- `gvar/library_books.gvar` — paste-ready gvar payload
- `gvar/README.md` — quick gvar setup steps
- `manifest.json` — alias manifest
