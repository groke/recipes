# Smothered Chicken Breasts

![Smothered Chicken Breasts](<Smothered Chicken Breasts.jpg>)

**Serves:** 4 · **Prep:** 30 min · **Cook:** 15 min · **Total:** 45 min

**Source:** <http://www.tasteofhome.com/recipes/smothered-chicken-breasts>

## Ingredients

- 4 boneless skinless chicken breast halves (6 ounces each)
- 1/4 teaspoon salt
- 1/4 teaspoon lemon-pepper seasoning
- 1 tablespoon canola oil
- 8 bacon strips
- 1 large onion sliced
- 1/2 cup packed brown sugar
- 1/2 cup shredded Colby-Monterey Jack cheese

## Directions

1. Sprinkle chicken with salt and lemon-pepper. In a large skillet, cook chicken in oil for 6-7 minutes on each side or until a thermometer reads 165degrees; remove and keep warm.
2. In same skillet, cook bacon over medium heat until crisp. Using a slotted spoon, remove to paper towels; drain, reserving 2 tablespoons drippings.
3. In drippings, saute onion and brown sugar until onion is tender and golden brown. Place two bacon strips on each chicken breast half; top with caramelized onions and cheese.

## Grid

```yaml
parts:
  - ingredients:
      - chicken: 4 boneless skinless chicken breast halves (6 oz each)
      - salt: 1/4 tsp salt
      - lemon_pepper: 1/4 tsp lemon-pepper seasoning
      - oil: 1 Tbsp canola oil
      - bacon: 8 bacon strips
      - onion: 1 large onion, sliced
      - brown_sugar: 1/2 cup packed brown sugar
      - cheese: 1/2 cup shredded Colby-Monterey Jack cheese
    steps:
      - id: season
        do: Sprinkle
        with: [chicken, salt, lemon_pepper]
      - id: sear
        do: Cook in a large skillet 6–7 min per side (165°F); keep warm
        with: [season, oil]
      - id: crisp
        do: In the same skillet, cook over medium until crisp; drain on paper towels, keeping 2 Tbsp drippings
        with: [bacon]
      - id: caramelize
        do: Sauté in the drippings until onion is tender and golden brown
        with: [crisp, onion, brown_sugar]
      - do: Top each breast with 2 bacon strips, the onions, and cheese
        with: [sear, caramelize, cheese]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, quick, sweet, savory, warm
