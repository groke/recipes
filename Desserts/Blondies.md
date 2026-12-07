# Blondies

![Blondies](<Blondies.jpg>)

SimplyRecipes.com

**Serves:** 9 · **Prep:** 10 min · **Cook:** 25 min · **Total:** 35 min

## Ingredients

- 6 Tbsp of butter melted
- 1/8 teaspoon of baking soda
- 1 cup brown sugar
- 1 Pinch salt
- 1 egg lightly beaten
- 1 cup of all-purpose flour
- 1 teaspoon vanilla
- 1/3 cup butterscotch chips Optionally chocolate chips or nuts
- 1/2 teaspoon baking powder

## Directions

1. Preheat the oven to 350°F. Lightly butter and flour an 8x8 pan.
2. Whisk together the melted butter and sugar in a bowl. Add the egg and vanilla extract and whisk.
3. Add the flour, baking soda, baking powder, and salt, mix it all together. Add the butterscotch chips or other mix-ins.
4. Pour dough into the pan and spread evenly. Bake for 20-25 minutes or until a toothpick comes out clean. Allow to cool. Cut into squares and serve. Makes 9 blondies.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Lightly butter and flour an 8x8 pan
notes:
  - Makes 9 blondies
parts:
  - ingredients:
      - butter: 6 Tbsp butter, melted
      - brown_sugar: 1 cup brown sugar
      - egg: 1 egg, lightly beaten
      - vanilla: 1 tsp vanilla
      - flour: 1 cup all-purpose flour
      - baking_soda: 1/8 tsp baking soda
      - baking_powder: 1/2 tsp baking powder
      - salt: Pinch of salt
      - chips: 1/3 cup butterscotch chips (or chocolate chips or nuts)
    steps:
      - id: whisk
        do: Whisk together
        with: [butter, brown_sugar]
      - id: egg_in
        do: Whisk in
        with: [whisk, egg, vanilla]
      - id: dry_in
        do: Mix in
        with: [egg_in, flour, baking_soda, baking_powder, salt]
      - id: chips_in
        do: Stir in
        with: [dry_in, chips]
      - do: Spread in the pan; bake 20–25 min until a toothpick comes out clean; cool and cut into squares
        with: [chips_in]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, sweet
