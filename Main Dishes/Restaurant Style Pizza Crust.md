# Restaurant Style Pizza Crust

**Serves:** 4 · **Prep:** 20 min · **Cook:** 30 min · **Total:** 20 min

## Ingredients

- 1 Tbsp active dry yeast
- 1 1/4 cup warm water (105 to 115 degrees)
- 3 Tbsp olive oil
- 1 Tbsp Honey
- 1/4 tsp Salt
- 3 Cups Flour

## Directions

1. Mix yeast and water in a small bowl. Cover and let stand until foamy, 5 to 10 minutes.
2. Mix the oil, honey, salt, and yeast mixture in a large bowl. Add flour. Adjust with water or flour if too dry or sticky, respectively.
3. Turn dough onto a floured surface and knead in more flour, ¼ cup at a time, until dough is moderately stiff and somewhat firm to the touch, about 6 minutes.
4. Lightly grease pizza pan(s) or a cookie sheet with oil. With a rolling pin, roll out dough on a floured surface. Gently stretch the dough to fill the pan.
5. Let dough rise a little while you make the sauce. Then add your choice of toppings. Bake at 375 degrees until golden brown, about 25 minutes.
6. Makes one 16 inch medium crust pizza or two 12 inch thin crust pizzas or four 8 inch thin crust pizzas.

## Grid

```yaml
setup:
  - Preheat oven to 375°F
  - Lightly grease pizza pan(s) or a cookie sheet with oil
notes:
  - Makes one 16-inch medium-crust pizza, two 12-inch thin-crust pizzas, or four 8-inch thin-crust pizzas.
parts:
  - ingredients:
      - yeast: 1 Tbsp active dry yeast
      - water: 1 1/4 cups warm water (105–115°F)
      - oil: 3 Tbsp olive oil
      - honey: 1 Tbsp honey
      - salt: 1/4 tsp salt
      - flour: 3 cups flour
      - more_flour: More flour for kneading
      - sauce: Pizza sauce
      - toppings: Toppings of your choice
    steps:
      - id: proof
        do: Mix in a small bowl; cover, let stand until foamy, 5–10 min
        with: [yeast, water]
      - id: dough
        do: Mix in a large bowl; add flour; adjust with water or flour if too dry or sticky
        with: [oil, honey, salt, proof, flour]
      - id: knead
        do: Knead on a floured surface, adding flour 1/4 cup at a time, until moderately stiff, about 6 min
        with: [dough, more_flour]
      - id: roll
        do: Roll out on a floured surface; stretch to fill the pan; let rise a little
        with: [knead]
      - do: Top; bake until golden brown, about 25 min
        with: [roll, sauce, toppings]
```

---

Subcategory: Pizza and Calzones
Tags: vegetarian, oven, savory
