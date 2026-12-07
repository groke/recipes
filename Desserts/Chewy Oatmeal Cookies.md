# Chewy Oatmeal Cookies

![Chewy Oatmeal Cookies](<Chewy Oatmeal Cookies.jpg>)

Mom's Best Cookie – a Nancy Hunter recipe ** “We ate thousands of these!” - per Theresa Belli Emerson

**Serves:** 4 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 cup all-purpose flour
- 2 eggs
- 3/4 Tbsp baking soda
- 1 1/3 cups packed brown sugar
- 1/2 tsp salt
- 1 tsp vanilla
- 1 tsp cinnamon
- 2 cups old fashioned oats
- 1/4 tsp nutmeg
- 1 cup raisins (optional)
- 3/4 cup shortening
- 1 cup chopped nuts (optional)

## Directions

1. Combine flour, salt, soda and spices into a bowl. Add shortening, brown sugar, eggs, and vanilla; beat until smooth – about 2 minutes. Stir in oats, raisins and nuts. Drop by heaping spoonfuls onto greased cookie sheet. Bake at 350 for 12 to 15 minutes.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Grease a cookie sheet
parts:
  - ingredients:
      - flour: 1 cup all-purpose flour
      - salt: 1/2 tsp salt
      - soda: 3/4 Tbsp baking soda
      - cinnamon: 1 tsp cinnamon
      - nutmeg: 1/4 tsp nutmeg
      - shortening: 3/4 cup shortening
      - brown_sugar: 1 1/3 cups packed brown sugar
      - eggs: 2 eggs
      - vanilla: 1 tsp vanilla
      - oats: 2 cups old-fashioned oats
      - raisins: 1 cup raisins (optional)
      - nuts: 1 cup chopped nuts (optional)
    steps:
      - id: dry
        do: Combine in a bowl
        with: [flour, salt, soda, cinnamon, nutmeg]
      - id: beat
        do: Add; beat until smooth, about 2 min
        with: [dry, shortening, brown_sugar, eggs, vanilla]
      - id: stir
        do: Stir in
        with: [beat, oats, raisins, nuts]
      - do: Drop heaping spoonfuls on the sheet; bake 12–15 min
        with: [stir]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, quick, sweet
