"""Donut Duel: The 1 kg High-Protein Recipe (variant 2).

Writes one complete, original donut recipe for 1 kg of high-protein
flour to /output/entry.txt. Pure stdlib, deterministic, no network.

Variant 2 is a filled bombolone: a molten chocolate heart piped into
warm dough balls, rolled in cinnamon sugar or drizzled with salted
caramel. It differs from variant 1 (classic ring donuts with vanilla
and chocolate glaze) in flavour, filling, technique, structure and
toppings.
"""

RECIPE = (
    "CHOCO LAVA BOMBOLONI (1 KG HIGH-PROTEIN FLOUR)\n"
    "\n"
    "Warm pillowy balls, molten chocolate heart, rolled in cinnamon "
    "sugar.\n"
    "\n"
    "INGREDIENTS: 1000 g high-protein flour, 11 g instant yeast, "
    "150 g sugar, 12 g salt, 3 eggs + 2 yolks, 420 ml milk, 120 g "
    "butter, 200 g chocolate, 120 ml cream. Makes 20.\n"
    "\n"
    "1. Bloom yeast in 40C milk, 1 tbsp sugar; rest 10 min until "
    "foamy.\n"
    "2. Mix flour, sugar, salt, eggs, yolks, milk mix. Knead 10 min, "
    "add butter, knead 8 min until smooth. Rest 15 min.\n"
    "3. Shape 20 balls of 85 g; proof 45 min at 28C.\n"
    "4. Fry at 170C, 2 min per side, until golden; drain 3 min.\n"
    "5. Melt chocolate in hot cream, cool 10 min; pipe 25 g into "
    "each warm ball.\n"
    "\n"
    "TOPPING 1 CINNAMON SUGAR: roll in 100 g sugar + 2 tsp "
    "cinnamon.\n"
    "TOPPING 2 SALTED CARAMEL: drizzle caramel, salt, 30 g "
    "peanuts.\n"
    "\n"
    "TIPS: 1) Hold oil at 170C, fry 4 at a time; cold oil makes "
    "them greasy. 2) Proof until doubled and wobbly; under-proofed "
    "ones stay dense. 3) Fill while warm; eat in 4 hours or warm "
    "8 sec to revive softness."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
