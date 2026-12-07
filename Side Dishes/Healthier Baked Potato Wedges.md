# Healthier Baked Potato Wedges

**Cuisine:** American · **Serves:** 8 · **Prep:** 15 min · **Cook:** 35 min · **Total:** 50 min

## Ingredients

- 4 large baking potatoes
- 4 Tbsp olive oil
- 1/2 cup flour
- 4 tsp onion powder
- 4 tsp garlic powder
- 2 tsp seasoned salt
- 1/2 tsp black pepper

## Directions

1. Line a baking sheet with foil. Pour olive oil onto the foil and spread around with a pastry brush.
2. Cut each potato lengthwise in half. Cut each half into into 4 long wedges. Cut each long wedge in half across the middle.
3. Add remaining ingredients to a large bowl. Toss the potato wedges into the flour mixture until coated evenly.
4. Distribute the wedges onto the foil in a single layer.
5. Bake at 450 degrees for 15 minutes. Remove baking sheet from oven, turn each wedge over on the pan.
6. Return to oven and bake another 20 minutes.
7. Serve warm with Homemade Fry Sauce.

## Grid

```yaml
setup:
  - Preheat oven to 450°F
  - Line a baking sheet with foil
notes:
  - Serve warm with Homemade Fry Sauce.
parts:
  - ingredients:
      - oil: 4 Tbsp olive oil
      - potatoes: 4 large baking potatoes
      - flour: 1/2 cup flour
      - onion_powder: 4 tsp onion powder
      - garlic_powder: 4 tsp garlic powder
      - seasoned_salt: 2 tsp seasoned salt
      - pepper: 1/2 tsp black pepper
    steps:
      - id: oil_pan
        do: Pour onto the foil; spread with a pastry brush
        with: [oil]
      - id: cut
        do: Halve lengthwise; cut each half into 4 wedges; cut each wedge in half crosswise
        with: [potatoes]
      - id: coat
        do: Toss in a large bowl until evenly coated
        with: [cut, flour, onion_powder, garlic_powder, seasoned_salt, pepper]
      - id: spread
        do: Spread on the oiled foil in a single layer
        with: [coat, oil_pan]
      - do: Bake 450°F 15 min; turn each wedge; bake 20 min more
        with: [spread]
```

---

Subcategory: Potatoes
Tags: vegetarian, oven, savory, warm
