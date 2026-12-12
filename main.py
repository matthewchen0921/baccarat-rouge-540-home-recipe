"""Write the home-recipe entry text to /output/entry.txt."""

import os

ENTRY = (
    "Inspired-by original, not the commercial formula. Weigh (0.01 g "
    "scale) a 10.00 g concentrate (perfumery suppliers): Iso E Super "
    "3.00, Hedione 1.60, Virginia cedarwood 1.20, DPG 1.20, "
    "ambroxan 0.80, cedramber (amberwood) 0.60, jasmine abs. 0.40, "
    "fir balsam abs. 0.40, low-atranol oakmoss 10% in DPG 0.40, "
    "ethyl maltol (sugar cane) 0.25, Safraleine (saffron) 0.15. "
    "Warm DPG; dissolve ambroxan + ethyl maltol; add Iso E Super, "
    "Hedione, then cedar, cedramber, fir, jasmine, oakmoss; "
    "Safraleine last, dropwise—it bullies. Rest sealed, amber "
    "glass, 7 days dark; shake daily. Dilute 2.00 g + 8.00 g "
    "perfumer's alcohol = 20% parfum (1.50+8.50 = 15%). Macerate "
    "3–4 weeks cool/dark, blotter weekly: ready when saffron melts "
    "into sweet amberwood, alcohol bite gone; filter if cloudy. "
    "Wear 1–2 sprays on pulse points, unrubbed. Patch-test 24 h; "
    "oakmoss/jasmine allergens—never exceed suppliers' IFRA "
    "leave-on limits; avoid broken skin/eyes/flames/children. "
    "Store upright, cool, dark; use in a year."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
