# Creamy Herbed Chicken Stew

![Creamy Herbed Chicken Stew](<Creamy Herbed Chicken Stew.jpg>)

**Serves:** 8 · **Prep:** 20 min · **Cook:** 7 hr 40 min · **Total:** 8 hr

## Ingredients

- 4 cups baby carrots halved
- 3 Chicken breasts, boneless and skinless
- 4 yukon gold potatoes cut into 1 inch pieces
- 3 cups chicken broth
- 1 cup onion chopped
- 1 cup celery sliced
- 1 tsp dried thyme
- 1 cup whole milk or half and half
- 2 tsp salt
- 3/4 cup white flour
- 2 tsp Herbes de Provence
- 1 cup frozen peas

## Directions

1. Place carrots, potatoes, onion, and celery in slow cooker. Add herbs and spices. Place chicken on vegetables. Pour broth over the top.
2. Cover and cook on low heat for 7 hours or high for 4 hours.
3. Add peas, cook 10 minutes.
4. Remove chicken and vegetables from cooker to a serving dish using a slotted spoon. Cover with aluminum foil; keep warm. Increase cooker to high heat setting. Mix milk and flour into the liquid in the cooker. Cover and cook 15 minutes; pour over chicken and vegetables.
5. Serve with biscuits or breadsticks.

## Grid

```yaml
notes:
  - Serve with biscuits or breadsticks.
parts:
  - ingredients:
      - carrots: 4 cups baby carrots, halved
      - potatoes: 4 Yukon gold potatoes, 1-inch pieces
      - onion: 1 cup onion, chopped
      - celery: 1 cup celery, sliced
      - thyme: 1 tsp dried thyme
      - herbes: 2 tsp Herbes de Provence
      - salt: 2 tsp salt
      - chicken: 3 chicken breasts, boneless and skinless
      - broth: 3 cups chicken broth
      - peas: 1 cup frozen peas
      - milk: 1 cup whole milk or half and half
      - flour: 3/4 cup white flour
    steps:
      - id: layer
        do: Put vegetables and seasonings in the slow cooker; set chicken on top; pour broth over
        with: [carrots, potatoes, onion, celery, thyme, herbes, salt, chicken, broth]
      - id: cook
        do: Cover; cook low 7 hr or high 4 hr
        with: [layer]
      - id: peas_in
        do: Add; cook 10 min
        with: [cook, peas]
      - id: thicken
        do: Lift chicken and vegetables to a dish, cover with foil; turn cooker to high; stir into the liquid; cover, cook 15 min
        with: [peas_in, milk, flour]
      - do: Pour the sauce over the chicken and vegetables
        with: [thicken]
```

---

Subcategory: Stews
Tags: chicken, slow-cooker, savory, warm
