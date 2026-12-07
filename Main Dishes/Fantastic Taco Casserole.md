# Fantastic Taco Casserole

![Fantastic Taco Casserole](<Fantastic Taco Casserole.jpg>)

**Cuisine:** Mexican · **Serves:** 8 · **Prep:** 25 min · **Cook:** 30 min · **Total:** 25 min

**Source:** <http://www.food.com/recipe/fantastic-taco-casserole-155186>

## Ingredients

- 1 lb ground beef
- 1 package taco seasoning
- 1 can refried beans
- 2 cups monterey jack cheese divided
- 1 cup Mild Salsa
- 1 Green onions chopped
- 1 (2 1/3 ounce) can sliced black olives
- 1 tomato chopped
- 2 cups corn chips (coarsely crushed or chopped)

## Directions

1. Brown ground beef and drain.
2. Add taco seasoning and cook according to package directions, adding proper amount of water.
3. Put corn chips on bottom of 8x8" dish.
4. Cook refried beans on stove until hot.
5. Add 1/2 cheese and all of the salsa to the refried beans. Stir until combined.
6. Pour bean mix over corn chips in dish.
7. Add beef to top of beans.
8. Sprinkle remaining cheese over top.
9. Sprinkle green onions and black olives over cheese.
10. Bake in a 375 degree oven until the cheese is sufficiently melted, less than 5 minutes.
11. Take out of oven and sprinkle chopped tomatoes on top. Wait 1-2 minutes and then serve.

## Grid

```yaml
setup:
  - Preheat oven to 375°F
parts:
  - title: Taco meat
    id: meat
    ingredients:
      - beef: 1 lb ground beef
      - seasoning: 1 package taco seasoning
      - water: Water as the package directs
    steps:
      - id: brown
        do: Brown; drain
        with: [beef]
      - do: Add; cook as the package directs
        with: [brown, seasoning, water]
  - title: Beans
    id: beans
    ingredients:
      - refried: 1 can refried beans
      - cheese: 1 cup Monterey Jack cheese
      - salsa: 1 cup mild salsa
    steps:
      - id: heat
        do: Heat on the stove
        with: [refried]
      - do: Stir in until combined
        with: [heat, cheese, salsa]
  - title: Casserole
    ingredients:
      - chips: 2 cups corn chips, coarsely crushed
      - cheese: 1 cup Monterey Jack cheese
      - onions: 1 green onion, chopped
      - olives: 1 (2 1/3 oz) can sliced black olives
      - tomato: 1 tomato, chopped
    steps:
      - id: layer
        do: Spread chips in an 8x8 dish; pour beans over; top with meat
        with: [chips, beans, meat]
      - id: top
        do: Sprinkle over
        with: [layer, cheese, onions, olives]
      - id: bake
        do: Bake until the cheese melts, under 5 min
        with: [top]
      - do: Sprinkle on; wait 1–2 min, then serve
        with: [bake, tomato]
```

---

Subcategory: Casseroles
Tags: beef, oven, stovetop, quick, savory, warm
