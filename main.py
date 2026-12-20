import os

# Drafting notes (kept so the revision trail is visible):
# Draft 1: 'Add a soft egg and chili oil to make instant noodles taste better.' (true but dull, two upgrades)
# Draft 2: 'Stir egg yolk and chili crisp into the noodles for a rich sauce.' (closer, no technique)
# Revision 1: made it one upgrade, a yolk-and-chili-crisp emulsion loosened with noodle water.
# Revision 2: added 'off the heat' for practicality and glossy, fiery, silk-coated for sensory detail, ending on dan dan.
ENTRY = 'Whisk an egg yolk with chili crisp and hot noodle water, toss the noodles through off the heat, and they turn glossy, fiery and silk-coated like restaurant dan dan.'
LIMIT = 180

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
