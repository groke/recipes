# Baked Sweet & Sour Chicken

![Baked Sweet & Sour Chicken](<Baked Sweet & Sour Chicken.jpg>)

**Cuisine:** Chinese · **Serves:** 4 · **Prep:** 15 min · **Cook:** 1 hr · **Total:** 1 hr 15 min

## Ingredients

- 3-4 boneless chicken breasts
- salt + pepper
- 1 cup cornstarch
- 2 eggs, beaten
- 1/4 cup canola oil
- 3/4 cup sugar
- 4 tbs ketchup
- 1/2 cup distilled white vinegar
- 1 tbs soy sauce
- 1 tsp garlic salt

## Directions

1. Preheat oven to 325 degrees.
2. Season chicken with salt and pepper.
3. Working in two batches, toss the chicken pieces in cornstarch and then coat with the egg.
4. Heat the oil over medium-high heat and again in two batches, brown the chicken, turning it so that all sides are browned but not cooked through.
5. Place the chicken in a single layer in a foil lined 9x13 inch baking dish.
6. Wisk together the sauce ingredients in a small bowl.
7. Pour sauce evenly over the chicken and turn the chicken to ensure each piece is coated.
8. Bake for 1 hour, turning the chicken every 15 minutes.
9. Our dear friend Bobbi Bolton made this for our family when we visited her at her home near Bend, Oregon in 2015. She is a very good cook and we loved this meal!

## Grid

```yaml
setup:
  - Preheat oven to 325°F
  - Line a 9x13-inch baking dish with foil
notes:
  - Our dear friend Bobbi Bolton made this for our family when we visited her near Bend, Oregon in 2015.
parts:
  - ingredients:
      - chicken: 3–4 boneless chicken breasts
      - salt_pepper: Salt and pepper
      - cornstarch: 1 cup cornstarch
      - eggs: 2 eggs, beaten
      - oil: 1/4 cup canola oil
      - sugar: 3/4 cup sugar
      - ketchup: 4 Tbsp ketchup
      - vinegar: 1/2 cup distilled white vinegar
      - soy: 1 Tbsp soy sauce
      - garlic_salt: 1 tsp garlic salt
    steps:
      - id: season
        do: Season
        with: [chicken, salt_pepper]
      - id: dredge
        do: In two batches, toss in cornstarch, then coat with egg
        with: [season, cornstarch, eggs]
      - id: brown
        do: Brown all sides in hot oil over medium-high, in two batches (not cooked through)
        with: [dredge, oil]
      - id: sauce
        do: Whisk in a small bowl
        with: [sugar, ketchup, vinegar, soy, garlic_salt]
      - do: Lay chicken in the dish; pour sauce over and turn to coat; bake 1 hr, turning every 15 min
        with: [brown, sauce]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, oven, fried, sweet, savory, warm
