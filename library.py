<drac2>
# Westmarch Library alias
# Data format: Rarity|Title|BookLanguage|MainText|CommentaryLanguage|Commentary

default_data = '''
Common|Ballads of the River Road|Common|A travelogue with practical road lore.
Common|Farmhouse Remedies|Common|Simple tonics and salves copied by village healers.
Uncommon|Treatise on Fey Bargains|Sylvan|A cautionary catalog of old pacts and prices.
Uncommon|Stonecunning Primer|Dwarvish|Notes on pressure seams and hidden dwarf vault marks.
Rare|The Ember Concordance|Draconic|A fragmented account of pacts made with elder wyrms.|Infernal|Later scholars argue half the 'translations' are political inventions.
Rare|Veil Cartography|Elvish|Maps of crossing points between mortal roads and moonlit ways.|Undercommon|Margins disagree on distances, suggesting deliberate misdirection.
Ancient|Chronicle of the First Lantern|Celestial|A liturgical history describing a light that predated kingdoms.|Deep Speech|Commentators split on whether the 'Lantern' was a relic, star, or entity.
Ancient|Salt Tablets of Nerath|Primordial|Eroded tablets on empire law and ritual taxation.|Abyssal|A hostile gloss reframes civic rites as conquest propaganda.
'''.strip()

gvar_id = "d0c3b7d2-72c5-490f-9c38-87c3d7891f36"
args_lower = [a.lower() for a in &ARGS&]
use_local = "--local" in args_lower
gvar_data = get_gvar(gvar_id) or ""
raw_data = default_data if use_local else (gvar_data or default_data)

# 1) Luck roll determines rarity tier
luck_roll = vroll("1d20")
if luck_roll.total >= 20:
    rarity_rolled = "Ancient"
elif luck_roll.total >= 15:
    rarity_rolled = "Rare"
elif luck_roll.total >= 10:
    rarity_rolled = "Uncommon"
else:
    rarity_rolled = "Common"

dc_by_rarity = {
    "common": 10,
    "uncommon": 14,
    "rare": 18,
    "ancient": 19,
}

# 2) Parse data and optionally filter by search term
rows = [line.split('|') for line in raw_data.split('\n') if '|' in line]
search_term = " ".join([a for a in &ARGS& if not a.startswith("-")]).strip().lower()

if search_term:
    rows = [r for r in rows if search_term in r[1].strip().lower()]

rarity_pool = [r for r in rows if r[0].strip().lower() == rarity_rolled.lower()]
pool = rarity_pool if rarity_pool else rows

if not pool:
    book = [
        "Common",
        "A Dusty Tome",
        "Common",
        "The pages are too weathered to read.",
        "",
        "",
    ]
else:
    book = randchoice(pool)

book_rarity = book[0].strip().title() if len(book) > 0 else "Common"
book_title = book[1].strip() if len(book) > 1 else "A Dusty Tome"
book_lang = book[2].strip() if len(book) > 2 else "Common"
main_text = book[3].strip() if len(book) > 3 else "The book is blank."
commentary_lang = book[4].strip() if len(book) > 4 else ""
commentary_text = book[5].strip() if len(book) > 5 else ""

# 3) Character / language logic
char = character()
reader_name = name if char else "A traveler"
int_mod = char.stats.get_mod("int") if char else 0

known_langs_raw = "common"
if char:
    known_langs_raw = char.cvars.get("languages", "") or char.cvars.get("langs", "") or "common"
known_langs = [l.strip().lower() for l in known_langs_raw.replace(';', ',').split(',') if l.strip()]

uses_comprehend = "--comprehend" in args_lower or "-c" in args_lower
is_common_text = book_lang.lower() == "common"
knows_main_language = book_lang.lower() in known_langs

if uses_comprehend or is_common_text:
    roll_expr = "1d20"
    language_note = "Normal (Comprehend Languages/Common text)"
elif knows_main_language:
    roll_expr = "2d20kh1"
    language_note = "Advantage (known language)"
else:
    roll_expr = "2d20kl1"
    language_note = "Disadvantage (unknown language)"

understanding_roll = vroll(f"{roll_expr}+{int_mod}")
understanding_dc = dc_by_rarity.get(book_rarity.lower(), 10)
understand_success = understanding_roll.total >= understanding_dc

# 4) Rare/Ancient commentary rules
commentary_line = ""
if book_rarity.lower() in ["rare", "ancient"] and commentary_text:
    commentary_known = commentary_lang.lower() in known_langs if commentary_lang else False

    if uses_comprehend or commentary_lang.lower() == "common":
        commentary_roll_expr = "1d20"
        commentary_note = "Normal"
    elif commentary_known:
        commentary_roll_expr = "2d20kh1"
        commentary_note = "Advantage"
    else:
        commentary_roll_expr = "2d20kl1"
        commentary_note = "Disadvantage"

    interpretation_penalty = 1 if book_rarity.lower() == "rare" else 2
    commentary_dc = understanding_dc + interpretation_penalty
    commentary_roll = vroll(f"{commentary_roll_expr}+{int_mod}")
    commentary_success = commentary_roll.total >= commentary_dc

    if commentary_success:
        commentary_line = (
            f"\n\n**Commentary ({commentary_lang}):** {commentary_roll} vs DC {commentary_dc} ({commentary_note})"
            f"\n> {commentary_text}"
        )
    else:
        commentary_line = (
            f"\n\n**Commentary ({commentary_lang}):** {commentary_roll} vs DC {commentary_dc} ({commentary_note})"
            "\n> The commentary is contradictory or too obscure to trust."
        )

# 5) Output
result_line = f"**Result:** Success! You understand *{book_title}*.\n> {main_text}" if understand_success else "**Result:** Failure. The writing remains unclear."
source_note = "local fallback table" if use_local or not gvar_data else f"gvar `{gvar_id}`"

title = f"{reader_name} searches the library"
color = "#FFD700" if book_rarity.lower() == "ancient" else ("#9370DB" if book_rarity.lower() == "rare" else ("#2E8B57" if book_rarity.lower() == "uncommon" else "#7289DA"))

desc = (
    f"**Luck:** {luck_roll} -> **{rarity_rolled}** shelf"
    f"\n**Book Found:** *{book_title}* ({book_rarity})"
    f"\n**Main Text Language:** {book_lang}"
    f"\n**Understanding Check:** {understanding_roll} vs DC {understanding_dc} ({language_note})"
    f"\n{result_line}"
    f"{commentary_line}"
    f"\n\n*Source: {source_note}*"
)
</drac2>
-title "{{title}}" -desc "{{desc}}" -color "{{color}}"
