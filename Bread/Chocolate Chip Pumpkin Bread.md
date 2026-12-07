# Chocolate Chip Pumpkin Bread

![Chocolate Chip Pumpkin Bread](<Chocolate Chip Pumpkin Bread.jpg>)

**Serves:** 50 · **Prep:** 20 min · **Cook:** 1 hr 10 min · **Total:** 1 hr 30 min

## Ingredients

- 1 and 1/2 cups unsalted butter (3 sticks)
- 1 tsp salt
- 3 and 3/4 cups sugar
- 1 and 1/2 tsps cinnamon
- 9 large eggs
- 1 tsp ground nutmeg
- 3 tsp vanilla
- 1 tsp ground ginger
- 3 cup canned pumpkin (29 oz can)
- 5 and 1/4 cups flour
- 1 cup milk
- 3 tsp baking powder
- 2 and 1/4 cup chocolate chips
- 3 tsp baking soda

## Directions

1. Line five 9x5 inch loaf pans with parchment paper or grease and flour it, set aside. Heat oven to 325 degrees.
2. Cream butter and sugar, add eggs, vanilla, pumpkin.
3. In a separate bowl sift together flour, baking powder, baking soda, salt and spices.
4. Alternate adding portions of the flour mixture and the milk into the sugar mixture.
5. Fold in chocolate chips.
6. Put batter into loaf pans. Bake for about an hour until a toothpick inserted into the middle comes out clean (except for melted chocolate).
7. Allow pan to cool for 15 minutes. Carefully loosen the edges of the bread from the pan with a knife. Remove bread from pan and set on cooling rack to finish cooling. Makes 5 loaves.

## Grid

```yaml
setup:
  - Preheat oven to 325°F
  - Line five 9x5-inch loaf pans with parchment, or grease and flour them
notes:
  - Makes 5 loaves.
parts:
  - ingredients:
      - butter: 1 1/2 cups unsalted butter (3 sticks)
      - sugar: 3 3/4 cups sugar
      - eggs: 9 large eggs
      - vanilla: 3 tsp vanilla
      - pumpkin: 3 cups canned pumpkin (29 oz can)
      - flour: 5 1/4 cups flour
      - powder: 3 tsp baking powder
      - soda: 3 tsp baking soda
      - salt: 1 tsp salt
      - cinnamon: 1 1/2 tsp cinnamon
      - nutmeg: 1 tsp ground nutmeg
      - ginger: 1 tsp ground ginger
      - milk: 1 cup milk
      - chips: 2 1/4 cups chocolate chips
    steps:
      - id: cream
        do: Cream together
        with: [butter, sugar]
      - id: wet
        do: Add; mix
        with: [cream, eggs, vanilla, pumpkin]
      - id: dry
        do: Sift together in a separate bowl
        with: [flour, powder, soda, salt, cinnamon, nutmeg, ginger]
      - id: batter
        do: Add flour mixture and milk alternately
        with: [wet, dry, milk]
      - id: fold
        do: Fold in
        with: [batter, chips]
      - do: Fill pans; bake about 1 hr until a toothpick comes out clean; cool 15 min in pan, loosen edges, finish on a rack
        with: [fold]
```

---

Subcategory: Pumpkin Bread
Tags: vegetarian, oven, sweet
