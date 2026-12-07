# Fluffy Pancakes

![Fluffy Pancakes](<Fluffy Pancakes.jpg>)

**Cuisine:** American · **Serves:** 3 · **Prep:** 20 min · **Cook:** 30 min · **Total:** 20 min

## Ingredients

- 1 cup Flour
- 1/4 cup Sugar
- 3 tsp Baking Powder
- 1/2 tsp Salt
- 1 Egg
- 3 tbsp Butter (Melted)
- 1 cup Milk

## Directions

1. Mix dry ingredients in a medium mixing bowl. Add melted butter, egg and milk.
2. Mix with a whisk until mixed but still lumpy, do not over mix. Pour onto a hot griddle set at 300-325 degrees, into desired pancake sizes.
3. Flip pancake when the batter starts to bubble, but before the underside to too brown.
4. Cooking is finished when the cake is golden brown. Serves 3 Adults, or 2 Adults and two small children

## Grid

```yaml
setup:
  - Heat a griddle to 300–325°F
notes:
  - Serves 3 adults, or 2 adults and two small children.
parts:
  - ingredients:
      - flour: 1 cup flour
      - sugar: 1/4 cup sugar
      - bp: 3 tsp baking powder
      - salt: 1/2 tsp salt
      - butter: 3 Tbsp butter, melted
      - egg: 1 egg
      - milk: 1 cup milk
    steps:
      - id: dry
        do: Mix in a medium bowl
        with: [flour, sugar, bp, salt]
      - id: batter
        do: Add; whisk until mixed but still lumpy (do not overmix)
        with: [dry, butter, egg, milk]
      - id: pour
        do: Pour onto the hot griddle in desired sizes
        with: [batter]
      - id: flip
        do: Flip when the batter bubbles, before the underside gets too brown
        with: [pour]
      - do: Cook until golden brown
        with: [flip]
```

---

Subcategory: Pancakes
Tags: vegetarian, stovetop, quick, sweet, warm
