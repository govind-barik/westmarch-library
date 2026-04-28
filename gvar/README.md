# GVAR setup

1. Create a new Avrae gvar.
2. Paste the contents of `gvar/library_books.gvar` as the gvar value.
3. Copy that gvar id into `library.py` (`gvar_id` variable) if you changed it.

`!library` will still work without a gvar because the alias has a built-in fallback table.
Use `!library --local` to force local fallback data for quick testing.
