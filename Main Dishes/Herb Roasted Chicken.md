# Herb Roasted Chicken

![Herb Roasted Chicken](<Herb Roasted Chicken.jpg>)

Also works well with turkey or turkey breast, just double the recipe according to the weight of the poultry.

**Serves:** 4 · **Prep:** 15 min · **Cook:** 1 hr 15 min · **Total:** 1 hr 30 min

## Ingredients

- 2-3 pound chicken
- 1/2 tsp salt
- 2 Tbsp butter softened
- 1/2 tsp ground sage
- 2 cloves garlic
- 1/2 tsp thyme
- 1 tsp dried basil
- 1/4 tsp pepper

## Directions

1. Rinse chicken and pat dry with paper towels. Place in roasting pan, breast side up. Mix herbs and butter together in small bowl then rub mixture over chicken. If desired, rub mixture under skin to flavor meat better.
2. Roast uncovered at 350 for 1 to 1 ¼ hours, until meat is no longer pink and drumsticks move in sockets. Let stand 10 minutes before carving.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
parts:
  - ingredients:
      - chicken: 2–3 lb chicken
      - butter: 2 Tbsp butter, softened
      - salt: 1/2 tsp salt
      - sage: 1/2 tsp ground sage
      - garlic: 2 cloves garlic
      - thyme: 1/2 tsp thyme
      - basil: 1 tsp dried basil
      - pepper: 1/4 tsp pepper
    steps:
      - id: prep
        do: Rinse; pat dry; set breast up in a roasting pan
        with: [chicken]
      - id: herb_butter
        do: Mix in a small bowl
        with: [butter, salt, sage, garlic, thyme, basil, pepper]
      - id: rub
        do: Rub over the chicken (and under the skin, if you like)
        with: [prep, herb_butter]
      - id: roast
        do: Roast uncovered 1–1 1/4 hours, until no longer pink and drumsticks move in their sockets
        with: [rub]
      - do: Let stand 10 min; carve
        with: [roast]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, oven, savory, warm
