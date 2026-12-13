import os

ENTRY = """Espresso-Susu Donuts (makes 12)
Dough: 350g bread flour, 45g sugar, 5g salt, 7g instant yeast, 1 egg (50g), 160g warm milk (38C), 40g soft butter, 1 tsp vanilla.
Glaze: 180g icing sugar, 45g sweetened condensed milk, 30g hot espresso, 1g salt; 10g cocoa to dust.
1. Whisk flour, sugar, salt, yeast. Add egg, milk, vanilla; mix 2 min. Rest 10 min.
2. Knead 6-8 min, adding butter in 3 parts, until smooth/stretchy (windowpane). Sticky? Add flour 5g at a time.
3. Cover; proof 60-75 min at 26-28C until doubled.
4. Roll 1.2cm thick, cut 8cm rounds, 2.5cm holes. On parchment, cover, proof 30-40 min at 26C until puffy, slowly springing back.
5. Heat 1L neutral oil to 175C. Fry 3-4 at a time, 60-75 sec/side, deep golden; hold 170-178C. Drain 2 min. Holes: 30 sec/side.
6. Whisk glaze glossy; thin with espresso 5g at a time. Dip warm tops 3 sec, drip 10 sec, dust cocoa. Set 10 min.
Tips: use a thermometer, proof fully (underproofed donuts drink oil), glaze warm for thin shine.
"""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
