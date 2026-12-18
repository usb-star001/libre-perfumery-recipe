import os

RECIPE = """Libre-inspired kitchen perfume (original, not YSL's formula): 30.0g, 15.0% load: fragrance 4.50g+alcohol 25.50g.
Top (g): lavender oil 0.60, mandarin 0.45, blackcurrant abs. 0.15, petitgrain 0.30.
Heart (g): lavender abs. 0.40, orange blossom abs. 0.45, jasmine abs. 0.35.
Base (g): musk (ethylene brassylate) 0.70, vanilla abs. 0.35, cedarwood 0.45, ambroxan (synthetic ambergris) 0.30. Sum 1.50+1.20+1.80=4.50g.
Method: 1) Weigh base>heart>top, 0.01g scale, into spray bottle. 2) Add alcohol, shake 20s. 3) Rest 18-22C 14 days, shake daily wk 1; blotter d7/14: ready when sting fades. 4) Chill 24h, filter.
Wear: 2 sprays, no rub: lavender-citrus 0-30m, orange blossom-jasmine 30m-3h, musk-cedar 3-8h.
Safety: patch-test 1 spray inside elbow; wait 24h, skip broken skin, stop if stings/reddens.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
