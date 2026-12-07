# Curried Coconut Chicken Recipe

![Curried Coconut Chicken Recipe](<Curried Coconut Chicken Recipe.jpg>)

**Cuisine:** Thai · **Serves:** 6 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://allrecipes.com/recipe/68532/curried-coconut-chicken/>

## Ingredients

- 2 pounds boneless skinless chicken breasts cut into 1/2-inch chunks
- 1 teaspoon salt and pepper or to taste
- 1 1/2 tablespoons vegetable oil
- 2 tablespoons curry powder
- 1/2 onion, thinly sliced
- 2 cloves garlic crushed
- 1 (14 ounce) can coconut milk
- 1 (14.5 ounce) can stewed diced tomatoes
- 1 (8 ounce) can tomato sauce
- 3 tablespoons sugar

## Directions

1. Season chicken pieces with salt and pepper.
2. Heat oil and curry powder in a large skillet over medium-high heat for two minutes. Stir in onions and garlic, and cook 1 minute more. Add chicken, tossing lightly to coat with curry oil. Reduce heat to medium, and cook for 7 to 10 minutes, or until chicken is no longer pink in center and juices run clear.
3. Pour coconut milk, tomatoes, tomato sauce, and sugar into the pan, and stir to combine. Cover and simmer, stirring occasionally, approximately 30 to 40 minutes.

## Grid

```yaml
parts:
  - ingredients:
      - chicken: 2 lbs boneless skinless chicken breasts, in 1/2-inch chunks
      - salt_pepper: 1 tsp salt and pepper, or to taste
      - oil: 1 1/2 Tbsp vegetable oil
      - curry: 2 Tbsp curry powder
      - onion: 1/2 onion, thinly sliced
      - garlic: 2 cloves garlic, crushed
      - coconut: 1 (14 oz) can coconut milk
      - tomatoes: 1 (14.5 oz) can stewed diced tomatoes
      - sauce: 1 (8 oz) can tomato sauce
      - sugar: 3 Tbsp sugar
    steps:
      - id: season
        do: Season
        with: [chicken, salt_pepper]
      - id: heat
        do: Heat in a large skillet over medium-high 2 min
        with: [oil, curry]
      - id: aromatics
        do: Stir in; cook 1 min
        with: [heat, onion, garlic]
      - id: cook
        do: Add chicken; toss to coat; cook over medium 7–10 min until no longer pink
        with: [season, aromatics]
      - do: Stir in; cover and simmer 30–40 min, stirring occasionally
        with: [cook, coconut, tomatoes, sauce, sugar]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, savory, warm
