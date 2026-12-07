# Caramel Gold

![Caramel Gold](<Caramel Gold.jpg>)

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 cup butter (NO substitute)
- 1 cup light corn syrup
- 2 1/4 cups brown sugar
- 1 can (15 ounce) sweetened condensed milk
- 1 dash salt
- 1 teaspoon vanilla

## Directions

1. Melt butter in a heavy 3 quart sauce pan.
2. Add sugar and salt.
3. Stir thoroughly. Note: I like to use a metal spatula to stir with so it helps keep it from burning.
4. Now stir in corn syrup.
5. Mix well.
6. Add sweetened condensed milk, stirring constantly.
7. Cook and stir over medium heat and heat to firm ball stage (245 degrees), about 12 to 15 minutes.
8. Remove from heat and add the vanilla.
9. Pour into a 9x9x2 buttered pan; cool, cut into squares (or make turtles by arranging two pecan halves on a buttered sheet of waxed paper and spooning a little caramel on top of the pecans, let cool, then spooning a little melted milk chocolate on top).
10. Enjoy when cooled.

## Grid

```yaml
setup:
  - Butter a 9x9x2 pan
notes:
  - Stir with a metal spatula; it helps keep the caramel from burning.
  - "For turtles: set pairs of pecan halves on buttered waxed paper, spoon a little caramel on top, let cool, then top with a little melted milk chocolate."
parts:
  - ingredients:
      - butter: 1 cup butter (no substitute)
      - brown_sugar: 2 1/4 cups brown sugar
      - salt: 1 dash salt
      - corn_syrup: 1 cup light corn syrup
      - condensed: 1 can (15 oz) sweetened condensed milk
      - vanilla: 1 tsp vanilla
    steps:
      - id: melt
        do: Melt butter in a heavy 3-qt saucepan; add sugar and salt; stir thoroughly
        with: [butter, brown_sugar, salt]
      - id: syrup
        do: Stir in; mix well
        with: [melt, corn_syrup]
      - id: cook
        do: Add, stirring constantly; cook and stir over medium heat to firm ball (245°F), 12–15 min
        with: [syrup, condensed]
      - id: flavor
        do: Remove from heat; add
        with: [cook, vanilla]
      - do: Pour into the pan; cool; cut into squares
        with: [flavor]
```

---

Subcategory: Candies
Tags: vegetarian, stovetop, sweet
