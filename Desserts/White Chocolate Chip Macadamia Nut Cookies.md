# White Chocolate Chip Macadamia Nut Cookies

**Serves:** 2 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 cup butter
- 1 tsp baking soda
- 1 cup sugar
- 1 tsp salt
- 1 cup brown sugar
- 1 1/2 cups oats
- 2 eggs
- 1 1/2 cups white chocolate chips
- 2 tsp vanilla extract
- 4 oz. bag macadamia nuts
- 2 1/2 cups flour

## Directions

1. Preheat oven to 350.
2. Mix flour, sugar, salt, and soda.
3. In a separate bowl, cream, butter, eggs and vanilla. Add flour mixture to butter mixture, mixing thoroughly. Stir in oats, then chips and nuts. Batter should be stiff.
4. Drop by spoonfuls on a baking sheet. Bake for 10 to 12 minutes until cookies are light golden brown. Cool for 3 minutes on cookie sheet, then place cookies on a wire rack.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
parts:
  - ingredients:
      - flour: 2 1/2 cups flour
      - sugar: 1 cup sugar
      - salt: 1 tsp salt
      - soda: 1 tsp baking soda
      - butter: 1 cup butter
      - brown_sugar: 1 cup brown sugar
      - eggs: 2 eggs
      - vanilla: 2 tsp vanilla extract
      - oats: 1 1/2 cups oats
      - chips: 1 1/2 cups white chocolate chips
      - nuts: 4 oz bag macadamia nuts
    steps:
      - id: dry
        do: Mix
        with: [flour, sugar, salt, soda]
      - id: creamed
        do: Cream in a separate bowl
        with: [butter, brown_sugar, eggs, vanilla]
      - id: dough
        do: Add flour mixture to butter mixture; mix thoroughly
        with: [creamed, dry]
      - id: stiff
        do: Stir in oats, then chips and nuts; batter should be stiff
        with: [dough, oats, chips, nuts]
      - do: Drop by spoonfuls on a baking sheet; bake 10–12 min until light golden; cool 3 min, then move to a rack
        with: [stiff]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, quick, sweet
