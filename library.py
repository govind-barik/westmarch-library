<drac2>
# 1. FETCH DATA FROM GVAR
# We will create this Gvar in the next step
gvar_id = "d0c3b7d2-72c5-490f-9c38-87c3d7891f36"
raw_data = get_gvar(gvar_id)

# 2. LUCK AND RARITY
luck_roll = vroll("1d20")
is_ancient = luck_roll.total == 20
rarity_rolled = "Ancient" if is_ancient else ("Rare" if luck_roll.total >= 15 else "Common")

# 3. PROCESS DATA
rows = [line.split('|') for line in raw_data.split('\n') if '|' in line]
pool = [r for r in rows if r[0].strip().lower() == rarity_rolled.lower()]

if not pool:
    book_title, book_lang, knowledge = "A Dusty Tome", "Common", "The pages are too weathered to read."
else:
    s = randchoice(pool)
    book_title = s[1]
    book_lang = s[2].strip()
    knowledge = s[3] if len(s) > 3 else "The book is blank."

# 4. CHARACTER LOGIC
char = character()
name = name if char else "A traveler"
known_langs = char.cvars.get("languages", "Common").lower() if char else "common"
int_mod = char.skills.intelligence.value if char else 0

# 5. ROLL
roll_str = "2d20kh1" if book_lang.lower() in known_langs or book_lang.lower() == "common" else "2d20kl1"
check_roll = vroll(f"{roll_str}+{int_mod}")
dc = 18 if is_ancient else 12
success = check_roll.total >= dc

# 6. OUTPUT
title = f"{name} searches the library..."
color = "#FFD700" if is_ancient else ("#00FF00" if rarity_rolled == "Rare" else "#7289da")
res_text = f"**Luck:** {luck_roll} (**{rarity_rolled}**)\n**Book:** *{book_title}*\n**Lang:** {book_lang}\n\n**Check:** {check_roll} (DC {dc})\n"
res_text += f"**Result:** Success!\n\n> {knowledge}" if success else "**Result:** Failure."
</drac2>
-title "{{title}}" -desc "{{res_text}}" -color "{{color}}"
