# Coconut Popcorn Chicken with sauces

at-home takeout

**Cuisine:** American Thai · **Serves:** 6 · **Prep:** 35 min · **Cook:** 30 min · **Total:** 35 min

## Ingredients

- 1 Tbsp Dijon mustard
- 1/4 cup plain Greek yogurt OR olive oil mayo
- 2 lbs boneless chicken breasts 2 inch cubes
- 1 1/2 cups shredded unsweetened coconut
- 1/2 cup Panko breadcrumbs
- 1/2 tsp paprika
- Salt and pepper
- EVOO for brushing

## Directions

1. In a bowl, whisk together the mustard and yogurt. Add the chicken and toss well to coat.
2. Preheat the oven to 425 degrees F. Lin a baking sheet with parchment.
3. Add the coconut, Panko paprika, and a pinch each of salt and pepper to a medium-sized bowl. Stir to combine.
4. Remove each piece of chicken from the mustard mix. dredge through the crumbs pressing gently to adhere. Place on a prepared baking sheet. Repeat until all chicken has been coated. Do not crowd the pan, use two baking sheets if needed.
5. Lightly brush the chicken with olive oil. Bake for 15-20 minutes until the chicken is cooked through. (160 degrees)
6. Serve the chicken topped with flaky salt, fresh cilantro, limes, Chili Lime Sauce and Creamy Honey Mustard for dipping.
7. Sweet Thai Chili Lime Sauce:
8. 1/4 cup sweet Thai chili sauce
9. 2 Tbsp ketchup
10. 1-2 cloves minced garlic
11. zest and juice from 1 lime
12. Creamy Honey Mustard:
13. 1/4 cup Dijon mustard
14. 1/4 cup honey
15. 1/4 cup Greek yogurt
16. 1 Tbsp olive oil
17. pinch of cayenne
18. salt to taste

## Grid

```yaml
setup:
  - Preheat oven to 425°F
  - Line a baking sheet with parchment
parts:
  - title: Chicken
    ingredients:
      - mustard: 1 Tbsp Dijon mustard
      - yogurt: 1/4 cup plain Greek yogurt or olive oil mayo
      - chicken: 2 lbs boneless chicken breasts, 2-inch cubes
      - coconut: 1 1/2 cups shredded unsweetened coconut
      - panko: 1/2 cup Panko breadcrumbs
      - paprika: 1/2 tsp paprika
      - salt_pepper: Pinch each of salt and pepper
      - evoo: EVOO for brushing
      - flaky_salt: Flaky salt
      - cilantro: Fresh cilantro
      - limes: Limes
    steps:
      - id: whisk
        do: Whisk in a bowl
        with: [mustard, yogurt]
      - id: coat
        do: Toss to coat
        with: [whisk, chicken]
      - id: crumbs
        do: Stir together in a medium bowl
        with: [coconut, panko, paprika, salt_pepper]
      - id: dredge
        do: Lift each piece from the mustard mix; press into crumbs; place on the sheet (use two sheets if crowded)
        with: [coat, crumbs]
      - id: bake
        do: Brush lightly; bake 15–20 min until cooked through (160°F)
        with: [dredge, evoo]
      - do: Top and serve with the sauces for dipping
        with: [bake, flaky_salt, cilantro, limes, chili_lime, honey_mustard]
  - title: Sweet Thai Chili Lime Sauce
    id: chili_lime
    ingredients:
      - chili: 1/4 cup sweet Thai chili sauce
      - ketchup: 2 Tbsp ketchup
      - garlic: 1–2 cloves garlic, minced
      - lime: Zest and juice from 1 lime
    steps:
      - do: Stir together
        with: [chili, ketchup, garlic, lime]
  - title: Creamy Honey Mustard
    id: honey_mustard
    ingredients:
      - mustard: 1/4 cup Dijon mustard
      - honey: 1/4 cup honey
      - yogurt: 1/4 cup Greek yogurt
      - oil: 1 Tbsp olive oil
      - cayenne: Pinch of cayenne
      - salt: Salt to taste
    steps:
      - do: Whisk together
        with: [mustard, honey, yogurt, oil, cayenne, salt]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, oven, quick, savory, warm
