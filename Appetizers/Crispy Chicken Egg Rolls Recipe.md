# Crispy Chicken Egg Rolls Recipe

![Crispy Chicken Egg Rolls Recipe](<Crispy Chicken Egg Rolls Recipe.jpg>)

**Serves:** 20 · **Prep:** 15 min · **Cook:** 15 min · **Total:** 30 min

**Source:** <http://www.iwashyoudry.com/2017/03/10/crispy-chicken-egg-rolls-recipe/>

## Ingredients

- 1 lb. ground chicken
- 2 tsp minced ginger
- 2 tsp minced garlic
- 2 1/2 cups shredded cabbage and carrots (coleslaw mix)
- 3 green onions sliced
- 2 1/2 tsp salt
- 2 tsp sugar
- 1 tbsp sesame oil
- 1/4 tsp Chinese five spice powder
- 20 egg roll wrappers
- 1 large egg beaten
- quart vegetable oil for frying

## Directions

1. Cook the ground chicken in a large wok or skillet over medium-high heat with the ginger and garlic until crumbly and no longer pink. Drain any excess fat and return skillet to heat.
2. Add in the cabbage and carrot mix, green onions, salt, sugar, sesame oil and Chinese five spice, stir and cook until cabbage and carrots are tender. Let mixture cool slightly. Place about 2 tablespoons of the chicken mixture on top of each egg roll wrapper and brush the edges of the wrappers with the beaten egg. Tightly roll up the egg rolls, enclosing the filling. Preheat your fryer to 375 degrees F. OR bring a heavy bottomed pot filled with about 2 inches of oil to temperature. Fry the egg rolls in the hot oil until golden brown. Drain on a paper towel lined plate and enjoy!

## Grid

```yaml
setup:
  - Preheat fryer to 375°F, or heat about 2 inches of oil in a heavy pot
parts:
  - ingredients:
      - chicken: 1 lb ground chicken
      - ginger: 2 tsp minced ginger
      - garlic: 2 tsp minced garlic
      - slaw: 2 1/2 cups coleslaw mix (shredded cabbage and carrots)
      - onions: 3 green onions, sliced
      - salt: 2 1/2 tsp salt
      - sugar: 2 tsp sugar
      - sesame: 1 Tbsp sesame oil
      - five_spice: 1/4 tsp Chinese five spice powder
      - wrappers: 20 egg roll wrappers
      - egg: 1 large egg, beaten
      - oil: 1 quart vegetable oil for frying
    steps:
      - id: brown
        do: Cook in a wok or skillet, medium-high, until crumbly and no longer pink; drain fat
        with: [chicken, ginger, garlic]
      - id: filling
        do: Stir in; cook until cabbage and carrots are tender; cool slightly
        with: [brown, slaw, onions, salt, sugar, sesame, five_spice]
      - id: roll
        do: Put about 2 Tbsp filling on each wrapper; brush edges with egg; roll up tightly
        with: [filling, wrappers, egg]
      - do: Fry in the hot oil until golden brown; drain on paper towels
        with: [roll, oil]
```

---

Tags: chicken, stovetop, fried, savory, warm
