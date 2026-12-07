# Chicken Stir Fry with Rice Noodles

![Chicken Stir Fry with Rice Noodles](<Chicken Stir Fry with Rice Noodles.jpg>)

**Cuisine:** Asian · **Serves:** 12 · **Prep:** 1 hr 20 min · **Cook:** 30 min · **Total:** 1 hr 20 min

**Source:** <http://natashaskitchen.com/2016/04/01/chicken-stir-fry-with-rice-noodles/>

## Ingredients

- 12 oz rice noodles or egg noodles
- 6 tablespoons vegetable oil
- 6 small skinless boneless chicken breasts cubed
- 1 sweet onion sliced
- 1 red bell pepper sliced
- 1 green bell pepper sliced
- 2 cups broccoli chopped
- 2 tablespoons peeled and shredded fresh ginger
- 2 tablespoons minced garlic
- 1 1/4 cup chicken broth
- 4 tablespoons soy sauce
- 4 tablespoons ketchup
- 2 teaspoon cornstarch
- 2 tablespoons minced cilantro
- 1 tablespoon sesame oil

## Directions

1. Bring medium size pot of salted water to a boil. Add noodles and cook them on medium heat for about 5 minutes, just until tender. Drain and stir in 2 tablespoons of vegetable oil, keep warm.
2. In a large wok or skillet, heat 4 tablespoons of vegetable oil over high heat, add chicken and stir-fry for about 5 minutes until chicken is cooked through. Remove chicken from the skillet.
3. Add onions to the skillet, cook 3 minutes.
4. In a small mixing bowl combine chicken broth, soy sauce, ketchup and cornstarch.
5. Add bell peppers, broccoli, garlic, ginger, and broth mixture to the skillet and stir-fry for more 3 minutes.
6. Add chicken and noodles to the skillet. Right before serving, sprinkle in cilantro and drizzle with sesame oil .

## Grid

```yaml
parts:
  - ingredients:
      - noodles: 12 oz rice noodles or egg noodles
      - oil_noodles: 2 Tbsp vegetable oil
      - oil_wok: 4 Tbsp vegetable oil
      - chicken: 6 small boneless skinless chicken breasts, cubed
      - onion: 1 sweet onion, sliced
      - red_pepper: 1 red bell pepper, sliced
      - green_pepper: 1 green bell pepper, sliced
      - broccoli: 2 cups broccoli, chopped
      - garlic: 2 Tbsp minced garlic
      - ginger: 2 Tbsp peeled, shredded fresh ginger
      - broth: 1 1/4 cups chicken broth
      - soy: 4 Tbsp soy sauce
      - ketchup: 4 Tbsp ketchup
      - cornstarch: 2 tsp cornstarch
      - cilantro: 2 Tbsp minced cilantro
      - sesame: 1 Tbsp sesame oil
    steps:
      - id: boil
        do: Cook in boiling salted water about 5 min, just until tender; drain
        with: [noodles]
      - id: warm
        do: Stir in; keep warm
        with: [boil, oil_noodles]
      - id: fry
        do: Heat in a wok over high heat; stir-fry about 5 min until cooked through; remove
        with: [oil_wok, chicken]
      - id: onions
        do: Cook in the wok 3 min
        with: [onion]
      - id: sauce
        do: Combine in a small bowl
        with: [broth, soy, ketchup, cornstarch]
      - id: veg
        do: Add to the wok; stir-fry 3 min
        with: [onions, red_pepper, green_pepper, broccoli, garlic, ginger, sauce]
      - do: Add chicken and noodles; just before serving, sprinkle with cilantro and drizzle with sesame oil
        with: [warm, fry, veg, cilantro, sesame]
```

---

Subcategory: Stir-Fries
Tags: chicken, stovetop, savory, warm
