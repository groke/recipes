# Deanna's Rolls

**Serves:** 24 · **Prep:** 30 min · **Cook:** 2 hr · **Total:** 2 hr

## Ingredients

- 2 yeast cakes
- 2 tsp salt
- 1/4 cup warm water
- 1 cup boiling water
- 1 tsp. Sugar
- 3 eggs, beaten
- 1/2 cup sugar
- 4 1/2 cup flour
- 1/2 cup butter

## Directions

1. Dissolve 2 yeast cakes in ¼ c. warm water, sprinkle with a tsp. of sugar and set aside.
2. In a bread-making bowl, cream ½ c. sugar, ½ c. butter, and 2 tsp. Salt. Add 1 cup boiling
3. water, stir well. When mixture has cooled, add yeast and eggs. Stir in flour, mixing well.
4. Allow dough to rise until doubled in bulk and bubbly. Punch down. Shape into rolls and place them on a cookie sheet. Allow to rise to doubled again.
5. Bake at 375 to 400 degrees for 8 to 10 minutes. Rub with butter immediately.
6. Yields 2 to 3 dozen rolls, depending on size.

## Grid

```yaml
setup:
  - Preheat oven to 375–400°F
notes:
  - Makes 2 to 3 dozen rolls, depending on size.
parts:
  - ingredients:
      - yeast: 2 yeast cakes
      - warm_water: 1/4 cup warm water
      - sugar_tsp: 1 tsp sugar
      - sugar: 1/2 cup sugar
      - butter: 1/2 cup butter
      - salt: 2 tsp salt
      - boiling: 1 cup boiling water
      - eggs: 3 eggs, beaten
      - flour: 4 1/2 cups flour
      - butter_top: Butter for rubbing on top
    steps:
      - id: proof
        do: Dissolve yeast in water; sprinkle with sugar; set aside
        with: [yeast, warm_water, sugar_tsp]
      - id: cream
        do: Cream together in a large bowl
        with: [sugar, butter, salt]
      - id: hot
        do: Stir in well; let cool
        with: [cream, boiling]
      - id: dough
        do: Add yeast and eggs; stir in flour, mixing well
        with: [hot, proof, eggs, flour]
      - id: rise
        do: Rise until doubled and bubbly; punch down; shape rolls on a cookie sheet; rise until doubled again
        with: [dough]
      - do: Bake 375–400°F 8–10 min; rub with butter right away
        with: [rise, butter_top]
```

---

Subcategory: Rolls and Buns
Tags: vegetarian, oven, savory, warm
