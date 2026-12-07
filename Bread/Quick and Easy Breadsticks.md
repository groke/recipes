# Quick and Easy Breadsticks

![Quick and Easy Breadsticks](<Quick and Easy Breadsticks.jpg>)

**Serves:** 8 · **Prep:** 20 min · **Cook:** 20 min · **Total:** 40 min

## Ingredients

- 1/4 cup butter or margarine
- 1 tablespoon oil
- 3 cups flour
- 1 teaspoon salt
- 1 tablespoon baking powder
- 3/4-1 cup milk
- 1 + 1/2 teaspoon garlic powder
- 1 tablespoon parsley flakes
- 1/2 teaspoon salt

## Directions

1. Preheat oven to 425 degrees. Place butter and oil in 9x13 pan and put in oven so butter melts as the oven heats up. Be careful not to let it burn!
2. Stir dry ingredients together, and gradually add milk, stirring until dough forms and leaves sides of bowl. I don't bother to actually measure out the milk - just add it gradually until there's enough. Add 1 teaspoon of the garlic powder and 1 tablespoon parsley flakes to the dough.
3. Knead 5-6 times in bowl; place on floured countertop and roll out into 9x13-inch rectangle. Then, sprinkle 1/2 teaspoon garlic powder and 1/2 teaspoon salt in the melted butter before placing dough in the pan.
4. Lay dough in pre-heated 9x13-inch pan, atop the melted butter/oil. Breadsticks may be sprinkled with parmesan cheese before baking. Cut into 1/2" strips. Bake at 425 degrees for 20 minutes.

## Grid

```yaml
setup:
  - Preheat oven to 425°F
notes:
  - No need to measure the milk; just add it gradually until there's enough.
parts:
  - ingredients:
      - flour: 3 cups flour
      - salt: 1 tsp salt
      - baking_powder: 1 Tbsp baking powder
      - milk: 3/4 to 1 cup milk
      - garlic: 1 tsp garlic powder
      - parsley: 1 Tbsp parsley flakes
      - butter: 1/4 cup butter or margarine
      - oil: 1 Tbsp oil
      - garlic_top: 1/2 tsp garlic powder
      - salt_top: 1/2 tsp salt
      - parmesan: Parmesan cheese (optional)
    steps:
      - id: dry
        do: Stir together
        with: [flour, salt, baking_powder]
      - id: dough
        do: Add gradually, stirring until dough forms and leaves the sides of the bowl
        with: [dry, milk]
      - id: knead
        do: Mix in; knead 5–6 times in the bowl; roll out to 9x13 on a floured counter
        with: [dough, garlic, parsley]
      - id: melt
        do: Melt in a 9x13 pan in the oven as it heats; don't let it burn
        with: [butter, oil]
      - id: pan
        do: Sprinkle into the melted butter
        with: [melt, garlic_top, salt_top]
      - do: Lay dough in the pan; sprinkle with Parmesan if you like; cut into 1/2-inch strips; bake 425°F 20 min
        with: [knead, pan, parmesan]
```

---

Subcategory: Rolls and Buns
Tags: vegetarian, oven, savory, warm
