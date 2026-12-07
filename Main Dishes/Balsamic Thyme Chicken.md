# Balsamic Thyme Chicken

![Balsamic Thyme Chicken](<Balsamic Thyme Chicken.jpg>)

**Cuisine:** Mediterranean · **Serves:** 3 · **Prep:** 30 min · **Cook:** 45 min · **Total:** 1 hr 15 min

## Ingredients

- 3 Tbsp butter
- 3 Tbsp balsamic vinegar
- 3 chicken breasts
- 1 tsp sugar
- garlic powder to taste
- 1/2 tsp salt
- 1/2 cup chicken broth
- 1/2 sweet onion sliced
- 1 tsp thyme

## Directions

1. Brown sides of chicken in a skillet with butter, garlic powder, salt, and pepper. Place chicken in a glass baking dish and set aside.
2. Pour broth and onions in the pan the chicken was cooked in, simmer 10 minutes. Remove onions from skillet with a slotted spoon and arrange them over the chicken.
3. Add vinegar, sugar and more salt and pepper to the skillet, simmer 5 minutes. Pour over chicken.
4. Cover and bake at 350 degrees for 30-35 minutes until chicken reaches 160 degrees.
5. Serve with rice and a salad or cooked vegetables.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
notes:
  - Serve with rice and a salad or cooked vegetables.
  - The directions never say when to add the thyme; this grid adds it with the vinegar.
parts:
  - ingredients:
      - chicken: 3 chicken breasts
      - butter: 3 Tbsp butter
      - garlic: Garlic powder to taste
      - salt: 1/2 tsp salt
      - pepper: Pepper
      - broth: 1/2 cup chicken broth
      - onion: 1/2 sweet onion, sliced
      - vinegar: 3 Tbsp balsamic vinegar
      - sugar: 1 tsp sugar
      - thyme: 1 tsp thyme
      - salt_pepper: More salt and pepper
    steps:
      - id: brown
        do: Brown both sides in a skillet; move to a glass baking dish
        with: [chicken, butter, garlic, salt, pepper]
      - id: simmer
        do: Simmer 10 min in the same skillet
        with: [broth, onion]
      - id: onions_on
        do: Lift onions out with a slotted spoon onto the chicken; keep the liquid in the skillet
        with: [brown, simmer]
      - id: sauce
        do: Add to the skillet; simmer 5 min; pour over the chicken
        with: [onions_on, vinegar, sugar, thyme, salt_pepper]
      - do: Cover; bake 350°F 30–35 min until chicken reaches 160°F
        with: [sauce]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, oven, stovetop, savory, warm
