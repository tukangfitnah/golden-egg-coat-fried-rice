# Output contract: writes exactly 995 ASCII chars, no trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
#!/usr/bin/env python3
"""Golden Egg-Coat Fried Rice: write the recipe to /output/entry.txt.

Stdlib only, no network, deterministic. The recipe is one fixed text:
a plain bowl of cold day-old rice upgraded by coating every grain in
beaten egg before it hits the wok, so the grains fry golden and stay
separate; a miso-soy sauce poured around the wok edge so it
caramelises instead of soaking in; chicken, sweetcorn, peas,
garlic, ginger and chilli; a scrambled egg folded through; 995
characters of plain ASCII, written with no trailing newline. Two
variation ideas and three tips included: cold rice, an untouched
first minute on max for smoky wok hei, sauce around the edge.
"""

import os

RECIPE = (
    "GOLDEN EGG-COAT FRIED RICE (serves 2)\n"
    "2 cups cold day-old rice, 2 eggs + 1 yolk, 150g chicken, 80g sweetcorn, 60g peas, 3 spring onions, 4 garlic cloves, 1 tsp ginger, 1 chilli.\n"
    "SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1 tsp miso, 1 tsp sesame oil, 1/2 tsp sugar, pinch white pepper.\n"
    "1. Toss rice with beaten egg + yolk till gold; rest 5 min.\n"
    "2. High heat, 1 tbsp oil: fry chicken 3 min; remove.\n"
    "3. Same wok: garlic, ginger, chilli 30 sec; corn, peas 1 min.\n"
    "4. Add rice, press flat, leave 1 min to char, toss 2 min on high.\n"
    "5. Push aside; scramble 1 egg 45 sec; fold in.\n"
    "6. Sauce around the wok edge; toss 1 min on high; fold in chicken, onions; rest 1 min.\n"
    "VARIATIONS: (1) Prawn & pineapple: 150g prawns, 80g pineapple for chicken/corn. (2) Veggie: 150g smoked tofu, 80g mushrooms, extra miso.\n"
    "TIPS: Cold day-old rice keeps grains separate. Don't stir the first minute on max: that pause makes wok hei. Sauce around the edge, never on the rice: it caramelises, not soaks in."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe length {len(text)} out of the 1-1000 range")
    if not text.strip():
        raise SystemExit("recipe is blank")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
