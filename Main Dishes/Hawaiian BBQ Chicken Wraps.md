# Hawaiian BBQ Chicken Wraps

![Hawaiian BBQ Chicken Wraps](<Hawaiian BBQ Chicken Wraps.jpg>)

**Cuisine:** Hawaiian · **Serves:** 4 · **Prep:** 30 min · **Cook:** 15 min · **Total:** 45 min

**Source:** <http://tastesbetterfromscratch.com/2016/03/hawaiian-bbq-chicken-wraps.html>

## Ingredients

- 1 Tbsp olive oil
- 2 boneless, skinless chicken breasts cut into bite-size pieces
- salt and pepper
- 1/2 cup barbecue sauce
- 1/2 cup shredded mozzarella cheese
- 2/3 cup chopped pineapple fresh or canned
- 1/4 red onion chopped
- 1 romaine heart chopped
- 1/4 cup fresh chopped cilantro
- 4-5 large wheat or white tortillas

## Directions

1. Heat oil in a large skillet over medium high heat. Add chicken pieces to the pan and season with salt and pepper. Cook, flipping once until chicken is cooked through and golden brown. Remove pan from heat. Add barbecue sauce to the pan and toss chicken to coat.Place tortilla on a plate. Layer with a spoonful of barbecue chicken, cheese, pineapple, onion, chopped romaine and cilantro. Roll, burrito style and secure with a toothpick. Serve immediately.

## Grid

```yaml
parts:
  - ingredients:
      - oil: 1 Tbsp olive oil
      - chicken: 2 boneless skinless chicken breasts, bite-size pieces
      - salt_pepper: Salt and pepper
      - bbq: 1/2 cup barbecue sauce
      - tortillas: 4–5 large wheat or white tortillas
      - cheese: 1/2 cup shredded mozzarella
      - pineapple: 2/3 cup chopped pineapple, fresh or canned
      - onion: 1/4 red onion, chopped
      - romaine: 1 romaine heart, chopped
      - cilantro: 1/4 cup chopped fresh cilantro
    steps:
      - id: cook
        do: Heat oil in a large skillet, medium-high; add chicken, season; cook, flipping once, until golden and cooked through
        with: [oil, chicken, salt_pepper]
      - id: coat
        do: Take off heat; add sauce and toss to coat
        with: [cook, bbq]
      - do: Layer on each tortilla; roll burrito style; secure with a toothpick; serve right away
        with: [coat, tortillas, cheese, pineapple, onion, romaine, cilantro]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, quick, sweet, savory, warm
