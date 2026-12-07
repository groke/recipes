# Chicken Parmigiana

![Chicken Parmigiana](<Chicken Parmigiana.jpg>)

Easy and delicious dish for when company comes.

**Cuisine:** Italian · **Serves:** 4 · **Prep:** 20 min · **Cook:** 20 min · **Total:** 40 min

## Ingredients

- 4 raw chicken breasts, thawed
- 2 Tbsp cooking oil
- 1/3 cup Italian seasoned bread crumbs (panko okay)
- 1/3 cup grated Parmesan cheese (Kraft okay)
- 1 egg whisked
- 1/2 cup flour
- 1 small zucchini sliced at an angle
- 1 14 oz can Italian stewed tomatoes
- 6 oz cooked penne pasta
- 6 oz mozzarella and asiago cheese blend
- 2 Tbsp fresh basil, julienned for garnish, optional
- 4 oz fresh Parmesan cheese for garnish

## Directions

1. Put a chicken breast into a plastic zip bag. Place the bag over a cutting board. Using a meat mallet or the end of rolling pin, flatten the thick end of the breast to match the thickness of the thin end. This will allow the meat to cook evenly and quickly.
2. Heat oil to medium high in large skillet.
3. In a shallow bowl, mix bread crumbs and Parmesan. Place flour in a separate shallow bowl. Dredge each piece of chicken in flour then egg then bread crumb mixture and place into the skillet.
4. Fry chicken on each side for 3 minutes or until under-cooked to 150 degrees. Remove the chicken to a baking pan, cover each piece with mozzarella cheese blend, and place the pan in 250 degree oven to finish cooking, melt the cheese, and keep warm while keeping the breading crispy and the meat tender.
5. Add tomatoes and zucchini to the skillet. Reduce heat to medium and cover. Allow to simmer until the zucchini is al dente and the sauce from the tomatoes has begun to thicken.
6. Optional: Separate the zucchini to one side of the pan. Using a handheld blender, lightly blend a few of the tomatoes to create a sauce if desired.
7. Remove chicken from the oven. Test that the chicken temperature has reached 165 degrees. Serve sauce over chicken and with penne pasta. Garnish with fresh Parmesan cheese and fresh basil if desired.

## Grid

```yaml
setup:
  - Preheat oven to 250°F
notes:
  - Flattening the thick end lets the chicken cook evenly and quickly.
  - The low oven finishes the chicken and melts the cheese while keeping the breading crisp.
  - The original card said "1/2 flour" with no unit; 1/2 cup matches similar recipes.
parts:
  - title: Chicken
    id: breaded
    ingredients:
      - chicken: 4 raw chicken breasts, thawed
      - oil: 2 Tbsp cooking oil
      - flour: 1/2 cup flour
      - egg: 1 egg, whisked
      - crumbs: 1/3 cup Italian seasoned bread crumbs (panko okay)
      - parmesan: 1/3 cup grated Parmesan cheese (Kraft okay)
      - mozzarella: 6 oz mozzarella and asiago cheese blend
    steps:
      - id: pound
        do: Flatten in a zip bag with a meat mallet to an even thickness
        with: [chicken]
      - id: heat
        do: Heat in a large skillet, medium-high
        with: [oil]
      - id: breading
        do: Mix in a shallow bowl
        with: [crumbs, parmesan]
      - id: dredge
        do: Dredge in flour, then egg, then crumbs
        with: [pound, flour, egg, breading]
      - id: fry
        do: Fry 3 min per side, to 150°F
        with: [dredge, heat]
      - do: Move to a baking pan; top with cheese; keep in the oven until 165°F
        with: [fry, mozzarella]
  - title: Sauce
    id: sauce
    ingredients:
      - tomatoes: 1 (14 oz) can Italian stewed tomatoes
      - zucchini: 1 small zucchini, sliced at an angle
    steps:
      - id: simmer
        do: Add to the skillet; cover and simmer on medium until the zucchini is al dente and the sauce thickens
        with: [tomatoes, zucchini]
      - do: "Optional: push the zucchini aside; lightly blend a few tomatoes with a hand blender"
        with: [simmer]
  - title: Chicken Parmigiana
    ingredients:
      - penne: 6 oz cooked penne pasta
      - parm_garnish: 4 oz fresh Parmesan cheese
      - basil: 2 Tbsp fresh basil, julienned (optional)
    steps:
      - do: Serve sauce over the chicken, with penne; garnish
        with: [breaded, sauce, penne, parm_garnish, basil]
```

---

Subcategory: Pasta
Tags: chicken, oven, stovetop, fried, savory, warm
