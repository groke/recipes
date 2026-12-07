# Pan Pizza Dough

**Serves:** 4 · **Prep:** 15 min · **Cook:** 30 min · **Total:** 15 min

## Ingredients

- 1 1/4 cup bread flour
- 1 tsp yeast
- 1 1/4 cup all purpose flour
- 1 tsp sugar
- 1 tsp salt
- 3/4 cup warm water

## Directions

1. Using bread machine: Place flours and salt in bread machine pan, stir manually. Add yeast, sugar and water. Program to dough setting. Top with desired ingredients. Bake at 425 until golden brown and cheese is melted.
2. Manually:
3. Sift flour and salt into a bowl.
4. In a separate small bowl, combine yeast, sugar and ¼ cup water. Set aside in a warm place until frothy. Add to flour mix with remaining water and oil. Mix to soft dough; knead 10 minutes until smooth. Place in greased bowl; cover with plastic wrap. Let rise for 45 minutes or until doubled in size.
5. Punch down dough and knead briefly. Oil a 12” pizza pan. Press dough to edges using your knuckles. Pinch up edge to make a rim.
6. Top with desired ingredients.
7. Bake at 425 until golden brown and cheese is melted.

## Grid

```yaml
setup:
  - Preheat oven to 425°F
notes:
  - "Bread machine: put the flours and salt in the pan and stir. Add the yeast, sugar and water; run the dough setting. Then top and bake as below."
parts:
  - ingredients:
      - bread_flour: 1 1/4 cups bread flour
      - ap_flour: 1 1/4 cups all-purpose flour
      - salt: 1 tsp salt
      - yeast: 1 tsp yeast
      - sugar: 1 tsp sugar
      - water: 1/4 cup warm water
      - water_rest: 1/2 cup warm water
      - oil: Oil
      - toppings: Toppings
    steps:
      - id: dry
        do: Sift into a bowl
        with: [bread_flour, ap_flour, salt]
      - id: proof
        do: Combine in a small bowl; set in a warm place until frothy
        with: [yeast, sugar, water]
      - id: dough
        do: Mix to a soft dough; knead 10 min until smooth
        with: [dry, proof, water_rest, oil]
      - id: rise
        do: Put in a greased bowl; cover with plastic wrap; rise 45 min or until doubled
        with: [dough]
      - id: shape
        do: Punch down; knead briefly; press to the edges of an oiled 12-inch pizza pan; pinch up a rim
        with: [rise]
      - do: Top; bake 425°F until golden brown and the cheese melts
        with: [shape, toppings]
```

---

Subcategory: Pizza and Calzones
Tags: vegetarian, oven, savory
