# Spicy Peanut Stir Fry

![Spicy Peanut Stir Fry](<Spicy Peanut Stir Fry.jpg>)

**Serves:** 4 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1/2 cup honey
- 1 Tbsp oil
- 1/4 cup chunky peanut butter
- 2 Tbsp soy sauce
- 1/4 cup unsalted peanuts (optional)
- 1/8 tsp crushed red pepper
- 2 chicken breasts uncooked, cubed
- 1 can Water chestnuts
- 1 cup frozen peas and carrots thawed
- 1 can Baby corn

## Directions

1. Combine first four ingredients into a sauce, set aside. In a large skillet, cook cubed chicken in canola oil until cooked through. Add vegetables and peanuts, continue heating and add sauce when vegetables have heated through. Serve over rice or linguine.

## Grid

```yaml
notes:
  - Serve over rice or linguine.
parts:
  - title: Sauce
    id: sauce
    ingredients:
      - honey: 1/2 cup honey
      - peanut_butter: 1/4 cup chunky peanut butter
      - soy: 2 Tbsp soy sauce
      - red_pepper: 1/8 tsp crushed red pepper
    steps:
      - do: Combine; set aside
        with: [honey, peanut_butter, soy, red_pepper]
  - title: Stir fry
    ingredients:
      - chicken: 2 chicken breasts, cubed
      - oil: 1 Tbsp oil
      - chestnuts: 1 can water chestnuts
      - peas_carrots: 1 cup frozen peas and carrots, thawed
      - corn: 1 can baby corn
      - peanuts: 1/4 cup unsalted peanuts (optional)
    steps:
      - id: cook
        do: Cook in a large skillet until cooked through
        with: [chicken, oil]
      - id: veg
        do: Add; heat through
        with: [cook, chestnuts, peas_carrots, corn, peanuts]
      - do: Add sauce; heat
        with: [veg, sauce]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, quick, sweet, savory, warm
