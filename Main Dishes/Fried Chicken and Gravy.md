# Fried Chicken and Gravy

![Fried Chicken and Gravy](<Fried Chicken and Gravy.jpg>)

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- Chicken drumsticks or thighs
- salt
- canola oil
- pepper
- 1/4 cup water
- paprika
- flour

## Directions

1. Remove excess fat from chicken pieces. Rinse chicken under running water, and coat with flour.
2. In a large skillet, heat ½ inch of oil over medium heat. When oil is hot, lay chicken pieces in oil, arranging to fit the most in your skillet. Brown chicken pieces on both sides. While browning on one side, sprinkle the top of the chicken pieces with generous amounts of seasoned salt, salt, pepper, and paprika. Season both sides of chicken.
3. When chicken is done, lift from the skillet with tongs and place on a plate lined with lots of paper towels. Cover loosely with foil and keep warm or place in oven on a baking pan.
4. Remove as much oil as possible from the drippings in your skillet. Thicken remaining drippings for a tasty gravy (add salt if needed) or make rice with the drippings.

## Grid

```yaml
notes:
  - Instead of gravy, you can make rice with the drippings.
parts:
  - ingredients:
      - chicken: Chicken drumsticks or thighs
      - flour: Flour
      - oil: Canola oil
      - seasoned_salt: Seasoned salt
      - salt: Salt
      - pepper: Pepper
      - paprika: Paprika
      - water: 1/4 cup water
    steps:
      - id: coat
        do: Trim fat; rinse; coat
        with: [chicken, flour]
      - id: heat
        do: Heat 1/2 inch in a large skillet, medium
        with: [oil]
      - id: brown
        do: Brown on both sides, seasoning each side generously
        with: [coat, heat, seasoned_salt, salt, pepper, paprika]
      - id: drain
        do: Drain on paper towels; cover loosely with foil to keep warm (or keep in the oven)
        with: [brown]
      - do: Pour off most of the oil; thicken the drippings into gravy (salt if needed); serve with the chicken
        with: [drain, water]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, fried, savory, warm
