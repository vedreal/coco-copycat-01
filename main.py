import os

ENTRY = """Paris Morning (inspired-by, not Chanel's formula) - 10ml spray
You need: 10ml spray bottle, perfumer's alcohol (or 190-proof vodka), droppers, craft-shop fragrance/essential oils below.
1. My twist, base first so it anchors not swamps: 6 drops white musk, 4 vanilla, 3 patchouli, 2 vetiver.
2. Heart: 8 May rose, 6 jasmine, 4 lychee. Roll bottle gently.
3. Top last, to keep it bright: 10 Sicilian/sweet orange, 8 bergamot FCF.
4. Fill with alcohol, cap, shake 10 seconds. Rest 48 hours in a dark cupboard; shake daily.
5. Test on paper, then skin (patch-test first). Too sharp? +1 vanilla. Too sweet? +1 bergamot. Too earthy? +2 orange.
Bright orange-bergamot opens, rose-jasmine-lychee blooms, then clean musk, vanilla and patchouli-vetiver linger.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
