# Natalyn Calzone Dough

![Natalyn Calzone Dough](<Natalyn Calzone Dough.jpg>)

**Serves:** 4 · **Prep:** 15 min · **Cook:** 30 min · **Total:** 15 min

**Source:** <http://allrecipes.com/recipe/244766/perfect-every-time-pizza-or-calzone-dough/>

## Ingredients

- 1/2 cup lukewarm water
- 1 package (.25 ounce) active dry yeast
- 1/2 cup water
- 2 tablespoons olive oil
- 2 tablespoons honey
- 1/2 teaspoon salt
- 3 cups all-purpose flour

## Directions

1. Mix 1/2 cup lukewarm water and yeast together in a bowl. Let stand until yeast softens and begins to form a creamy foam, about 5 minutes.
2. Combine 1/2 cup water, olive oil, honey, and salt in a separate bowl; add 1 cup flour and mix well. Mix yeast mixture into flour mixture. Add remaining flour, 1 cup at a time, until dough is well combined.
3. Knead dough on a floured work surface until dough is soft, smooth, and elastic, about 8 minutes. Roll dough into 4 calzone shapes.

## Grid

```yaml
parts:
  - ingredients:
      - warm_water: 1/2 cup lukewarm water
      - yeast: 1 package (.25 oz) active dry yeast
      - water: 1/2 cup water
      - oil: 2 Tbsp olive oil
      - honey: 2 Tbsp honey
      - salt: 1/2 tsp salt
      - flour: 1 cup all-purpose flour
      - flour_rest: 2 cups all-purpose flour
    steps:
      - id: proof
        do: Mix; let stand until creamy and foamy, about 5 min
        with: [warm_water, yeast]
      - id: base
        do: Combine in a separate bowl
        with: [water, oil, honey, salt]
      - id: flour_in
        do: Add; mix well
        with: [base, flour]
      - id: mix
        do: Mix in
        with: [flour_in, proof]
      - id: dough
        do: Add 1 cup at a time until well combined
        with: [mix, flour_rest]
      - do: Knead on a floured surface until soft, smooth, and elastic, about 8 min; shape into 4 calzones
        with: [dough]
```

---

Subcategory: Pizza and Calzones
Tags: vegetarian, oven, savory
