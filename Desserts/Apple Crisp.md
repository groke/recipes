# Apple Crisp

**Cuisine:** American · **Serves:** 8 · **Prep:** 20 min · **Cook:** 40 min · **Total:** 1 hr

## Ingredients

- 6 apples peeled, cored, and sliced
- 1 Tbsp lemon juice
- 1 tsp water
- 1 1/2 cups brown sugar firmly packed
- 3/4 cup flour
- 1 cup rolled oats
- 2 tsp cinnamon
- 1 cup butter softened

## Directions

1. Placed apples in a 9x13 inch baking dish. Sprinkle lemon juice and water over apples evenly.
2. Preheat oven to 375 degrees.
3. In a small bowl, combine all remaining ingredients until oat mixture is crumbly. Pour oat mixture evenly over apples. Bake for 40 minutes or until apples are tender and topping is golden at the edges.

## Grid

```yaml
setup:
  - Preheat oven to 375°F
parts:
  - ingredients:
      - apples: 6 apples, peeled, cored and sliced
      - lemon: 1 Tbsp lemon juice
      - water: 1 tsp water
      - brown_sugar: 1 1/2 cups brown sugar, packed
      - flour: 3/4 cup flour
      - oats: 1 cup rolled oats
      - cinnamon: 2 tsp cinnamon
      - butter: 1 cup butter, softened
    steps:
      - id: fruit
        do: Place in a 9x13 dish; sprinkle evenly
        with: [apples, lemon, water]
      - id: topping
        do: Combine in a small bowl until crumbly
        with: [brown_sugar, flour, oats, cinnamon, butter]
      - do: Spread over apples; bake 40 min until apples are tender and topping is golden at the edges
        with: [fruit, topping]
```

---

Subcategory: Fruit Crisps
Tags: vegetarian, oven, sweet, warm
