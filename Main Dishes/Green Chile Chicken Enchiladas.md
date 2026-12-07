# Green Chile Chicken Enchiladas

**Cuisine:** Mexican · **Serves:** 10 · **Prep:** 1 hr 1 min · **Cook:** 29 min · **Total:** 1 hr 30 min

## Ingredients

- 6 Chicken breasts, boneless and skinless
- 1 tsp salt
- 1 tsp garlic powder
- 2 Tbsp olive oil
- 12 Flour tortillas
- 2 28 oz cans Macado Green Chile Enchilada Sauce
- 1 tsp salt
- 4.5 cups shredded cheddar cheese

## Directions

1. If using raw tortillas, begin cooking them on the griddle until lightly golden brown on each side.
2. Season chicken with garlic powder and about 1 tsp salt. In a skillet, heat olive oil, then cook chicken until 165 degrees. Remove from pan and allow to rest for 10 minutes, then dice.
3. Heat enchilada sauce in the pan the chicken was just cooked in. Add 1 tsp salt to the sauce.
4. Coat the bottom of a 9x13 casserole dish with 1 cup of sauce.
5. Add diced chicken to the remaining sauce.
6. Pour 1/3 cup chicken sauce mixture and 1/4 cup shredded cheddar cheese to each tortilla, and wrap each one like a burrito.
7. Roll each tortilla in the sauce in the casserole dish before placing it in the dish.
8. If there is any remaining sauce after all the tortillas have been filled, pour the sauce over the enchiladas.
9. Cover with aluminum foil and bake at 400 degrees for 20 minutes.
10. Remove from oven, sprinkle remaining 1/2 cup of cheese over all the enchiladas. Bake for another 5 to 10 minutes until the cheese is melted.
11. Serve with Mexican or Spanish rice, corn, sour cream, and salsa or pico de gallo.

## Grid

```yaml
setup:
  - Preheat oven to 400°F
notes:
  - Serve with Mexican or Spanish rice, corn, sour cream, and salsa or pico de gallo.
parts:
  - title: Enchiladas
    ingredients:
      - tortillas: 12 flour tortillas
      - sauce: 2 (28 oz) cans Macado green chile enchilada sauce
      - salt_sauce: 1 tsp salt
      - cheese_fill: Shredded cheddar for filling (1/4 cup per tortilla)
      - cheese_top: Remaining 1/2 cup shredded cheddar (4 1/2 cups in all)
    steps:
      - id: griddle
        do: If raw, cook on a griddle until lightly golden on each side
        with: [tortillas]
      - id: heat
        do: Heat in the chicken's skillet
        with: [sauce, salt_sauce]
      - id: split
        do: Spread 1 cup sauce in a 9x13 dish; stir the diced chicken into the rest
        with: [heat, cooked_chicken]
      - id: fill
        do: Fill each with 1/3 cup chicken mix and 1/4 cup cheese; wrap like a burrito; roll in the dish's sauce and place in the dish; pour leftover sauce over
        with: [griddle, split, cheese_fill]
      - id: bake
        do: Cover with foil; bake 400°F 20 min
        with: [fill]
      - do: Sprinkle on; bake 5–10 min more until melted
        with: [bake, cheese_top]
  - title: Chicken
    id: cooked_chicken
    ingredients:
      - chicken: 6 chicken breasts, boneless and skinless
      - garlic: 1 tsp garlic powder
      - salt: 1 tsp salt
      - oil: 2 Tbsp olive oil
    steps:
      - id: season
        do: Season
        with: [chicken, garlic, salt]
      - do: Cook in hot oil in a skillet to 165°F; rest 10 min; dice
        with: [season, oil]
```

---

Subcategory: Tacos, Burritos and Enchiladas
Tags: chicken, oven, stovetop, savory, warm
