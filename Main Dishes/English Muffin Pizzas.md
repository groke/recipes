# English Muffin Pizzas

![English Muffin Pizzas](<English Muffin Pizzas.jpg>)

**Cuisine:** American · **Serves:** 4 · **Prep:** 10 min · **Cook:** 10 min · **Total:** 20 min

**Source:** <http://allrecipes.com/recipe/86649/fast-english-muffin-pizzas/>

## Ingredients

- 4 English muffins split
- 1/2 cup canned pizza sauce
- 2 cups shredded mozzarella cheese
- 16 slices pepperoni sausage

## Directions

1. Preheat the oven to 375 degrees F
2. Place the English muffin halves cut side up onto a baking sheet. Spoon some of the pizza sauce onto each one. Top with mozzarella cheese and pepperoni slices.
3. Bake for 10 minutes in the preheated oven, or until the cheese is melted and browned on the edges.

## Grid

```yaml
setup:
  - Preheat oven to 375°F
parts:
  - ingredients:
      - muffins: 4 English muffins, split
      - sauce: 1/2 cup canned pizza sauce
      - cheese: 2 cups shredded mozzarella cheese
      - pepperoni: 16 slices pepperoni
    steps:
      - id: arrange
        do: Place cut side up on a baking sheet
        with: [muffins]
      - id: top
        do: Spoon sauce on each; top with cheese and pepperoni
        with: [arrange, sauce, cheese, pepperoni]
      - do: Bake 375°F 10 min until cheese is melted and browned at the edges
        with: [top]
```

---

Subcategory: Pizza and Calzones
Tags: pork, oven, quick, savory, warm
