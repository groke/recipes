# Enchilada Casserole

Delicious and quick!

**Cuisine:** Mexican · **Serves:** 10 · **Prep:** 25 min · **Cook:** 25 min · **Total:** 50 min

## Ingredients

- 1 lb ground beef
- 1 medium onion diced
- 1/2 tsp pepper
- 1 Tbsp chili powder
- 1 8oz can tomato sauce
- 4 flour tortillas
- 2 Tbsp spreadable butter
- 1 4 oz can sliced olives drained
- 1 1/2 cups grated cheddar cheese
- 1/2 cup water

## Directions

1. Brown ground beef and onion until meat is cooked through, drain grease. Add pepper, chili powder, tomato sauce. Lightly spread tortillas with the butter and cut into fourths.
2. Preheat oven to 400 degrees.
3. Spray a 9x13 casserole dish with cooking spray. Alternate layering tortillas (butter side down), meat sauce, olives, and cheese. Pour the water over the top and bake 25 minutes, uncovered.
4. Serve with sour cream, salsa, cilantro, diced tomatoes, etc. Spanish Rice makes a nice side dish for this.

## Grid

```yaml
setup:
  - Preheat oven to 400°F
  - Spray a 9x13 casserole dish with cooking spray
notes:
  - Serve with sour cream, salsa, cilantro, diced tomatoes, etc.
  - Spanish Rice makes a nice side dish.
parts:
  - ingredients:
      - beef: 1 lb ground beef
      - onion: 1 medium onion, diced
      - pepper: 1/2 tsp pepper
      - chili: 1 Tbsp chili powder
      - tomato_sauce: 1 (8 oz) can tomato sauce
      - tortillas: 4 flour tortillas
      - butter: 2 Tbsp spreadable butter
      - olives: 1 (4 oz) can sliced olives, drained
      - cheese: 1 1/2 cups grated cheddar cheese
      - water: 1/2 cup water
    steps:
      - id: brown
        do: Brown until meat is cooked through; drain grease
        with: [beef, onion]
      - id: meat_sauce
        do: Stir in
        with: [brown, pepper, chili, tomato_sauce]
      - id: tort
        do: Spread lightly with butter; cut into fourths
        with: [tortillas, butter]
      - id: layer
        do: Layer in the dish, repeating — tortillas (butter side down), meat sauce, olives, cheese
        with: [tort, meat_sauce, olives, cheese]
      - do: Pour over the top; bake uncovered 25 min
        with: [layer, water]
```

---

Subcategory: Casseroles
Tags: beef, oven, stovetop, savory, warm
