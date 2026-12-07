# German Pancakes

![German Pancakes](<German Pancakes.jpg>)

Easy breakfast recipe to use a lot of eggs in a hurry.

**Serves:** 6 · **Prep:** 10 min · **Cook:** 20 min · **Total:** 30 min

## Ingredients

- 10 Eggs
- 1 cup Flour
- 1 cup Milk
- 1 teaspoon Salt
- 2 tablespoons Butter

## Directions

1. Place butter in 9 x 13 pan and place on middle rack of oven.
2. Preheat oven to 400.
3. Mix other ingredients thoroughly in a blender.
4. Pour mixture into pan over melted butter.
5. Bake for 20 minutes, it will grow quite large.
6. Remove from oven and let cool for a few minutes; the pancake will shrink .
7. Cut and serve with sprinkled powdered sugar or maple syrup.

## Grid

```yaml
setup:
  - Preheat oven to 400°F
parts:
  - ingredients:
      - butter: 2 Tbsp butter
      - eggs: 10 eggs
      - flour: 1 cup flour
      - milk: 1 cup milk
      - salt: 1 tsp salt
      - sugar: Powdered sugar
      - syrup: Maple syrup
    steps:
      - id: melt
        do: Melt in a 9x13 pan on the middle rack while the oven preheats
        with: [butter]
      - id: batter
        do: Mix thoroughly in a blender
        with: [eggs, flour, milk, salt]
      - id: bake
        do: Pour over the melted butter; bake 20 min (it puffs up a lot)
        with: [melt, batter]
      - do: Cool a few min (it shrinks); cut; serve with powdered sugar or maple syrup
        with: [bake, sugar, syrup]
```

---

Subcategory: Egg Dishes
Tags: vegetarian, oven, quick, sweet, warm
