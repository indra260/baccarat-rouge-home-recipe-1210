"""Write the recipe to /output/entry.txt, deterministically.

Entry for the make.fun competition "Baccarat Rouge 540: Write the Home
Recipe": an original inspired-by blend from the public notes, held to
the 1000-character gate the competition publishes.
"""

from pathlib import Path

RECIPE = (
    "Rouge-at-Home — an original blend inspired by the public notes, "
    "not the commercial formula.\n"
    "Buy from a perfumery supplier: the pre-diluted stocks below, "
    "perfumer's alcohol, pipettes, a 10ml glass spray bottle.\n"
    "Blend 36 drops (about 1.8ml), base first: ambroxan 20% (the "
    "ambergris glow) 10 drops, "
    "amberwood accord 6, oakmoss accord 10% 1, cedarwood 3, fir balsam "
    "20% 3. Then ethyl maltol 10% 6 (the sugar-cane sweetness), "
    "jasmine absolute 10% 4, and saffron absolute 1% 3 last — saffron "
    "is potent; more turns medicinal. Ambroxan and amberwood are the "
    "spine: warm, mineral amber. Fir, cedar and oakmoss dry it out so "
    "the sweetness never turns to candy.\n"
    "Rest the concentrate 48 hours, add 8.2ml perfumer's alcohol "
    "(10ml at about 18%), cap and macerate 3-4 weeks cool and dark, "
    "shaking daily the first week. It is settled when the "
    "saffron's edge softens into the amber sweetness on a blotter.\n"
    "Patch-test first. Wear 2 sprays to chest or neck; don't rub. "
    "Store upright, away from heat and light."
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe is {len(RECIPE)} characters, gate is 1-1000")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    if out.read_text(encoding="utf-8") != RECIPE:
        raise RuntimeError("read-back does not match the recipe")


if __name__ == "__main__":
    main()
