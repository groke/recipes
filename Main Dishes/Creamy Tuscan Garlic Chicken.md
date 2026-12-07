# Creamy Tuscan Garlic Chicken

![Creamy Tuscan Garlic Chicken](<Creamy Tuscan Garlic Chicken.jpg>)

**Cuisine:** Italian · **Serves:** 5 · **Prep:** 30 min · **Cook:** 15 min · **Total:** 45 min

**Source:** <http://therecipecritic.com/2016/05/creamy-tuscan-garlic-chicken/>

## Ingredients

- 1 1/2 pounds boneless skinless chicken breasts thinly sliced
- 2 Tablespoons olive oil
- 1 cup heavy cream
- 1/2 cup chicken broth
- 1 teaspoon garlic powder
- 1 teaspoon italian seasoning
- 1/2 cup parmesan cheese
- 1 cup spinach chopped
- 1/2 cup sun dried tomatoes

## Directions

1. In a large skillet add olive oil and cook the chicken on medium high heat for 3-5 minutes on each side or until brown on each side and cooked until no longer pink in center. Remove chicken and set aside on a plate.Add the heavy cream, chicken broth, garlic powder, italian seasoning, and parmesan cheese. Whisk over medium high heat until it starts to thicken. Add the spinach and sundried tomatoes and let it simmer until the spinach starts to wilt. Add the chicken back to the pan and serve over pasta if desired.

## Grid

```yaml
notes:
  - Serve over pasta if you like.
parts:
  - ingredients:
      - chicken: 1 1/2 lbs boneless skinless chicken breasts, thinly sliced
      - olive_oil: 2 Tbsp olive oil
      - cream: 1 cup heavy cream
      - broth: 1/2 cup chicken broth
      - garlic_powder: 1 tsp garlic powder
      - italian: 1 tsp Italian seasoning
      - parmesan: 1/2 cup Parmesan cheese
      - spinach: 1 cup spinach, chopped
      - tomatoes: 1/2 cup sun-dried tomatoes
    steps:
      - id: cook
        do: Cook in a large skillet, medium-high, 3–5 min per side until browned and no longer pink; set aside
        with: [chicken, olive_oil]
      - id: sauce
        do: Whisk in the same pan over medium-high until it starts to thicken
        with: [cream, broth, garlic_powder, italian, parmesan]
      - id: wilt
        do: Add; simmer until the spinach starts to wilt
        with: [sauce, spinach, tomatoes]
      - do: Return the chicken to the pan
        with: [cook, wilt]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, quick, savory, warm
