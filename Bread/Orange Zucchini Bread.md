# Orange Zucchini Bread

**Cuisine:** American · **Serves:** 6 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 4 eggs
- 1 1/2 cups sugar
- 3/4 cup oil
- 2/3 cup orange juice
- 2 cups zucchini shredded
- 3 1/4 cups flour
- 1 1/2 tsp baking powder
- 1 1/2 tsp baking soda
- 1 tsp salt
- 2 tsp orange rind grated
- 2 1/2 tsp cinnamon
- 1/2 tsp ground cloves
- 1/2 cup nuts (optional)
- 1 cup powdered sugar
- 3 Tbsp orange juice

## Directions

1. Grease two loaf pans.
2. In a large mixing bowl, beat eggs until thick and lemon colored. Gradually beat in sugar.
3. Add oil, orange juice, and zucchini.
4. Add remaining ingredients, mix well.
5. Preheat oven to 350.
6. Pour batter into loaf pans.
7. Bake for 45 to 55 minutes until knife inserted into the middle comes out clean.
8. Cool 10 minutes then remove the bread from the pans and place on a cooling rack.
9. In a small mixing bowl, mix glaze. Pour over breads while they're warm.
10. Wrap leftovers tightly and refrigerate.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Grease two loaf pans
notes:
  - Wrap leftovers tightly and refrigerate.
parts:
  - title: Bread
    id: bread
    ingredients:
      - eggs: 4 eggs
      - sugar: 1 1/2 cups sugar
      - oil: 3/4 cup oil
      - oj: 2/3 cup orange juice
      - zucchini: 2 cups zucchini, shredded
      - flour: 3 1/4 cups flour
      - bp: 1 1/2 tsp baking powder
      - soda: 1 1/2 tsp baking soda
      - salt: 1 tsp salt
      - rind: 2 tsp grated orange rind
      - cinnamon: 2 1/2 tsp cinnamon
      - cloves: 1/2 tsp ground cloves
      - nuts: 1/2 cup nuts (optional)
    steps:
      - id: beat
        do: Beat eggs in a large bowl until thick and lemon colored; gradually beat in sugar
        with: [eggs, sugar]
      - id: wet
        do: Add
        with: [beat, oil, oj, zucchini]
      - id: batter
        do: Add; mix well
        with: [wet, flour, bp, soda, salt, rind, cinnamon, cloves, nuts]
      - id: bake
        do: Pour into the pans; bake 350°F 45–55 min until a knife in the middle comes out clean
        with: [batter]
      - do: Cool 10 min; turn out onto a rack
        with: [bake]
  - title: Glaze
    ingredients:
      - powdered: 1 cup powdered sugar
      - oj: 3 Tbsp orange juice
    steps:
      - id: mix
        do: Mix in a small bowl
        with: [powdered, oj]
      - do: Pour over the warm breads
        with: [bread, mix]
```

---

Subcategory: Zucchini Bread
Tags: vegetarian, oven, sweet, make-ahead
