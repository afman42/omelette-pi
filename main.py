import os


RECIPE = """Lemon-Mushroom Cheddar Omelette (1 serving)
Ingredients: 2 large eggs; 1 tbsp cold water; 2 tsp butter; 40 g mushrooms; 20 g cheddar; 1 tsp chives; 1/4 tsp lemon zest; 1/8 tsp salt; 1/16 tsp black pepper.
1. Whisk eggs, water, salt and pepper until pale; heat off, 30 seconds.
2. Melt 1 tsp butter on medium heat; brown mushrooms, 3 minutes; remove.
3. Add remaining butter; pour eggs in when foamy. Low heat, 30 seconds.
4. Stir to fill gaps; cook until set, glossy. Low heat, 2 minutes.
5. Add mushrooms, cheddar, chives and zest; fold. Low heat, 30 seconds; rest off heat, 1 min.
Variations:
1. Tomato-basil: use 50 g diced tomato, 20 g mozzarella, 1 tsp basil; omit mushrooms and cheddar.
2. Smoky corn: use 40 g sweetcorn and 20 g feta; omit mushrooms and cheddar; add 1/8 tsp smoked paprika.
Tips:
1. Fluffy: water turns to steam, lifting curds.
2. Golden: low heat and butter brown the surface without scorching.
3. Never rubbery: remove while glossy; pan finishes it."""


def main():
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000
    assert text.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    output_path = os.path.join(out_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(text)


if __name__ == "__main__":
    main()
