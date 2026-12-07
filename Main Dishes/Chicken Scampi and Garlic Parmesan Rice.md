# Chicken Scampi and Garlic Parmesan Rice

Reminds us of a homemade Rice-a-Roni but better and with chicken.

**Cuisine:** American · **Serves:** 6 · **Prep:** 25 min · **Cook:** 20 min · **Total:** 45 min

## Ingredients

- 1 lb chicken tenderloins
- salt and pepper to taste
- 1/2 tsp garlic powder
- 2 Tbsp olive oil
- 1/2 cup butter (1 stick)
- 2 Tbsp garlic minced
- 1/4 tsp red pepper flakes
- 1 and 1/2 tsp salt, divided
- 1/2 cup dry white wine
- 1 and 1/2 cups white rice
- 3 cups chicken broth or stock
- 1/2 cup fresh grated Parmesan cheese

## Directions

1. Season chicken with salt, pepper, and garlic powder. Heat olive oil over medium high heat in a large skillet. Saute chicken on each side until just cooked through (160 degrees). Remove chicken from skillet, cover, keep warm.
2. Add butter, minced garlic, red pepper flakes, and 1/2 teaspoon of salt to the skillet. Saute garlic on medium heat for 2 minutes, stirring constantly. Do not allow to burn.
3. Increase skillet temperature to medium high and add white wine, stir vigorously. Cook for about 5 minutes until mixture is reduced by half. Remove from heat and set aside 3 tablespoons of this sauce for later.
4. Add rice to skillet with remaining butter sauce. Cook for 3 minutes until it begins to brown. Add chicken broth and 1 teaspoon of salt. Bring mixture to a boil, reduce heat to medium-low, stir the rice mixture once then cover pan and cook until rice is tender and has absorbed the liquid, about 20 minutes. Do not stir rice while cooking.
5. Sprinkle Parmesan over rice mixture then add chicken on top of the Parmesan. Drizzle reserved sauce over chicken. Cover and let stand 5 minutes. Garnish with more Parmesan and fresh parsley if desired.

## Grid

```yaml
parts:
  - ingredients:
      - chicken: 1 lb chicken tenderloins
      - salt_pepper: Salt and pepper to taste
      - garlic_powder: 1/2 tsp garlic powder
      - olive_oil: 2 Tbsp olive oil
      - butter: 1/2 cup (1 stick) butter
      - garlic: 2 Tbsp minced garlic
      - pepper_flakes: 1/4 tsp red pepper flakes
      - salt: 1/2 tsp salt
      - wine: 1/2 cup dry white wine
      - rice: 1 1/2 cups white rice
      - broth: 3 cups chicken broth or stock
      - salt_rest: 1 tsp salt
      - parmesan: 1/2 cup fresh grated Parmesan
      - garnish: More Parmesan and fresh parsley (optional)
    steps:
      - id: season
        do: Season
        with: [chicken, salt_pepper, garlic_powder]
      - id: saute
        do: Sauté in a large skillet, medium-high, until just cooked through (160°F); remove, cover, keep warm
        with: [season, olive_oil]
      - id: garlic_butter
        do: In the same skillet, sauté on medium 2 min, stirring constantly; don't burn
        with: [butter, garlic, pepper_flakes, salt]
      - id: reduce
        do: Raise to medium-high; stir in; cook 5 min until reduced by half; off heat, set aside 3 Tbsp
        with: [garlic_butter, wine]
      - id: toast
        do: Add to the rest of the sauce; cook 3 min until it starts to brown
        with: [reduce, rice]
      - id: simmer
        do: Add; boil, stir once, cover; cook on medium-low ~20 min until tender (don't stir)
        with: [toast, broth, salt_rest]
      - do: Sprinkle Parmesan over rice, top with chicken, drizzle with the reserved sauce; cover, rest 5 min; garnish
        with: [saute, simmer, parmesan, garnish]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, savory, warm
