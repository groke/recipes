# Chocolate Chip Cookies

![Chocolate Chip Cookies](<Chocolate Chip Cookies.jpg>)

Kevin's Favorite from Betty Crocker

**Serves:** 1 · **Prep:** 1 hr · **Cook:** 30 min · **Total:** 1 hr

## Ingredients

- 2/3 cup shortening
- 2 eggs
- 2/3 cup butter softened
- 2 tsp vanilla
- 1 cup sugar
- 3 cups flour
- 1 cup brown sugar
- 12 oz. Chocolate chips
- 1 tsp salt
- 1 tsp baking soda

## Directions

1. Cream fats and sugars together. Add egg, vanilla, salt and soda. Stir well. Add flour 1 cup at a time. Add chocolate chips. Using a standard spoon, scoop 12 cookies onto each cookie sheet. Bake at 375 for 8 minutes each. The first batch will take 9 minutes. Set aside on paper towels or flour sack towels to cool. To speed the process, measure cookies and set aside. This gives you cookies ready to place on cookie sheet when the next pan comes out of the oven. This recipe is doubled from the original as we eat a lot of them fast and love to share them too.

## Grid

```yaml
setup:
  - Preheat oven to 375°F
notes:
  - While a pan bakes, scoop the next batch so it's ready when the pan comes out.
  - This recipe is doubled from the original — we eat a lot of them and love to share them.
parts:
  - ingredients:
      - shortening: 2/3 cup shortening
      - butter: 2/3 cup butter, softened
      - sugar: 1 cup sugar
      - brown_sugar: 1 cup brown sugar
      - eggs: 2 eggs
      - vanilla: 2 tsp vanilla
      - salt: 1 tsp salt
      - soda: 1 tsp baking soda
      - flour: 3 cups flour
      - chips: 12 oz chocolate chips
    steps:
      - id: cream
        do: Cream together
        with: [shortening, butter, sugar, brown_sugar]
      - id: wet
        do: Add; stir well
        with: [cream, eggs, vanilla, salt, soda]
      - id: dough
        do: Add 1 cup at a time
        with: [wet, flour]
      - id: chips_in
        do: Stir in
        with: [dough, chips]
      - do: Scoop 12 per sheet with a standard spoon; bake 8 min (first batch 9 min); cool on paper or flour-sack towels
        with: [chips_in]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, sweet
