# Country-Fried Steak

![Country-Fried Steak](<Country-Fried Steak.jpg>)

Also known as chicken fried steak. Not to be confused with chicken. When they do chicken this way it is chicken fried chicken.

**Cuisine:** American · **Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 4 cuts cube steak
- 1 cup all-purpose flour
- 1 egg
- salt
- pepper
- paprika
- 1/4 cup milk
- cooking oil

### Cream Gravy

- 2 Tbsp oil
- 3/4 cup milk
- 3 Tbsp flour
- 3/4 cup water

## Directions

1. Mix flour with seasonings. In a separate bowl beat egg and milk. Dredge steaks in flour, then egg mixture, then flour again. Fry cutlets in ½ inch deep hot oil until golden brown on both sides.
2. Cream Gravy:
3. Use oil from steak frying, add flour and cook until browned Add milk and water. Thicken on low heat.

## Grid

```yaml
parts:
  - title: Steaks
    ingredients:
      - flour: 1 cup all-purpose flour
      - salt: Salt
      - pepper: Pepper
      - paprika: Paprika
      - egg: 1 egg
      - milk: 1/4 cup milk
      - steak: 4 cube steaks
      - oil: Cooking oil
    steps:
      - id: seasoned
        do: Mix
        with: [flour, salt, pepper, paprika]
      - id: wash
        do: Beat in a separate bowl
        with: [egg, milk]
      - id: dredge
        do: Dredge in flour, then egg, then flour again
        with: [steak, seasoned, wash]
      - id: fry
        do: Fry in 1/2 inch of hot oil until golden brown on both sides
        with: [dredge, oil]
      - do: Serve with the gravy
        with: [fry, gravy]
  - title: Cream Gravy
    id: gravy
    ingredients:
      - oil: 2 Tbsp oil from frying the steaks
      - flour: 3 Tbsp flour
      - milk: 3/4 cup milk
      - water: 3/4 cup water
    steps:
      - id: roux
        do: Cook until browned
        with: [oil, flour]
      - do: Add; thicken over low heat
        with: [roux, milk, water]
```

---

Subcategory: Meat - Steaks and Chops
Tags: beef, stovetop, fried, quick, savory, warm
