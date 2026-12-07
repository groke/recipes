# Homemade Caramels

Soft caramels we made as gifts at the holidays

**Cuisine:** American · **Serves:** 80 · **Prep:** 1 hr 5 min · **Cook:** 6 hr 55 min · **Total:** 8 hr

## Ingredients

- 2 cups grandulated sugar
- 2 cups heavy whipping cream
- 3/4 cup dark corn syrup
- 3/4 cup salted butter cut into chunks
- 1 tsp vanilla extract

## Directions

1. Prepare a 9x9 or 11x7 inch baking pan by lining the bottom and sides with one continuous piece of parchment paper.
2. Place sugar, corn syrup, butter, and 1 cup of the cream into a 4 quart pot and bring to a boil over medium heat, stirring constantly with a wooden spoon or heat resistant spatula.
3. Once it reaches a boil, heat the remaining cup of cream in the microwave for 45-60 seconds. Gradually add the cream in a slow stream to the pot while constantly stirring. You need to add it slowly enough that the caramel never stops boiling (if it stops, your caramel will become sugary/crystallized).
4. Stir frequently (and scrape the sides of the pan) as the mixture begins to thicken and then stir constantly as it starts to darken. Cook until it reaches 240-242 degrees F. You can use the cold water test by spooning a little of the caramel into cold water, let it sit for a few seconds and then pull it out. If it can hold the shape of a ball then it's done. If not, keep cooking and repeat the test.
5. Remove from heat and stir in the vanilla. Pour into the prepared dish.
6. Let the caramels cool completely before cutting, about 6 hours or overnight.
7. Hold two sides of the parchment paper and lift the caramel out of the pan. Using a sharp knife cut caramels into squares.
8. Wrap each caramel using pre-cut cellophane wrappers or cut wax paper strips 5 inches long and then cut each strip into thirds to get pieces that are about 4 inches wide. Best if eaten in one week but may last as long as two weeks.
9. *For every 1,000 feet above sea level, reduce cooking temperature by 2 degrees.
10. **We goofed once by not cooking it long enough which made a perfect caramel sauce to put over waffles, cheesecake, etc.

## Grid

```yaml
setup:
  - Line a 9x9 or 11x7 pan with one continuous piece of parchment
notes:
  - "Cold water test: spoon a little caramel into cold water for a few seconds. If it holds a ball shape, it's done."
  - For every 1,000 feet above sea level, lower the cooking temperature by 2°F.
  - Best eaten within a week, but they can last two weeks.
  - We once undercooked it, which made a perfect caramel sauce for waffles, cheesecake and more.
parts:
  - ingredients:
      - sugar: 2 cups granulated sugar
      - corn_syrup: 3/4 cup dark corn syrup
      - butter: 3/4 cup salted butter, in chunks
      - cream: 1 cup heavy whipping cream
      - cream_rest: 1 cup heavy whipping cream (the rest)
      - vanilla: 1 tsp vanilla extract
    steps:
      - id: boil
        do: Bring to a boil in a 4-quart pot, medium heat, stirring constantly
        with: [sugar, corn_syrup, butter, cream]
      - id: warm
        do: Microwave 45–60 sec
        with: [cream_rest]
      - id: add
        do: Add in a slow stream, stirring, so it never stops boiling (or it turns sugary)
        with: [boil, warm]
      - id: cook
        do: Cook to 240–242°F, stirring often and scraping the sides, then constantly as it darkens
        with: [add]
      - id: pour
        do: Off heat, stir in; pour into the pan; cool completely, about 6 hours or overnight
        with: [cook, vanilla]
      - do: Lift out by the parchment; cut into squares; wrap each in cellophane or wax paper
        with: [pour]
```

---

Subcategory: Candies
Tags: vegetarian, stovetop, sweet, make-ahead
