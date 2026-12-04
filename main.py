import os

TEXT = """Charred Corn, Gochujang-Butter Omelette (20cm pan)
3 eggs (150g), 1 tbsp water, 1/4 tsp salt, 1/8 tsp pepper; 90g corn; 35g mozzarella, 25g cheddar, grated; 1 scallion, sliced; 15g butter, 2 tsp gochujang, 1 tsp honey, 1 tsp lime juice, 1/2 tsp sesame.
1) Whisk eggs, water, salt, pepper 30 sec, streak-free; rest 2 min.
2) Medium-high, dry pan: corn 3 min, char-spotted; 5g butter, 30 sec; plate.
3) Medium-low: 10g butter, gochujang, honey, 30 sec, brick-red foam.
4) Eggs in; stir 45 sec, edges in: soft curds, glossy-wet top, no pools.
5) Low: corn, cheeses, scallion over half; cover 20 sec, molten, stretchy.
6) Off heat: fold, slide out, rest 30 sec; lime juice, sesame on top.
Variations: 1) 60g rice for corn, medium-high 3 min, crisp-edged, cheddar only. 2) 80g cherry tomatoes, medium-high 2 min, 1 tsp sugar; mozzarella only, 2 scallions.
Tips: 1) Salted, rested eggs set tender. 2) Medium-low: high heat = rubbery; gentle = golden, silky. 3) Fold while top shines wet; rest: fluffy."""


def main():
    assert 1 <= len(TEXT) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
