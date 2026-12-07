# Crock Pot Corn Chowder

![Crock Pot Corn Chowder](<Crock Pot Corn Chowder.jpg>)

Easy and filling recipe great for lunch or dinner.

**Cuisine:** American · **Serves:** 8 · **Prep:** 20 min · **Cook:** 7 hr · **Total:** 7 hr 20 min

## Ingredients

- 6-8 potatoes peeled and diced
- 1 16oz can Creamed Corn
- 1 16 oz can Whole Corn
- 2 cups Chicken broth
- 8 oz diced ham
- 1 cup diced onions
- 1/4 cup butter
- 2 cups Half-and-half cream

## Directions

1. Place potatoes, onions, and chicken broth in the slow cooker on low for 7-8 hours. Use a hand blender to mash ingredients together into a chowder. Add butter, half and half, ham, and both cans of corn. Cook an additional 30 minutes to heat through. Optional: Add 2-3 cubed baked potatoes for texture.

## Grid

```yaml
notes:
  - For more texture, add 2–3 cubed baked potatoes (optional).
parts:
  - ingredients:
      - potatoes: 6–8 potatoes, peeled and diced
      - onions: 1 cup diced onions
      - broth: 2 cups chicken broth
      - butter: 1/4 cup butter
      - half_half: 2 cups half-and-half
      - ham: 8 oz diced ham
      - creamed_corn: 1 (16 oz) can creamed corn
      - whole_corn: 1 (16 oz) can whole corn
    steps:
      - id: slow
        do: Slow cook on low 7–8 hr
        with: [potatoes, onions, broth]
      - id: mash
        do: Mash with a hand blender into a chowder
        with: [slow]
      - do: Add; cook 30 min more to heat through
        with: [mash, butter, half_half, ham, creamed_corn, whole_corn]
```

---

Subcategory: Chowders
Tags: pork, slow-cooker, savory, warm
