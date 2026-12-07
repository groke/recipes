# Keto Cheesesteak Pepper Boats

Similar to stuffed pepper but assembled differently

**Cuisine:** American · **Serves:** 4 · **Prep:** 25 min · **Cook:** 20 min · **Total:** 45 min

## Ingredients

- 4 bell peppers
- 1 Tbsp vegetable oil
- 16 oz cremini mushrooms (optional) sliced
- kosher salt
- black pepper
- 1 lb beef sirloin steak sliced thinly
- 2 tsp Italian seasoning
- 16 slices provolone cheese
- freshly chopped parsley for garnish
- green onions, sliced for garnish

## Directions

1. Preheat oven to 325 degrees. Place peppers on a large baking dish and bake until tender, about 20 minutes.
2. In a large skillet over medium-high heat, heat oil. Add onions and mushrooms, season with salt and pepper. Cook until soft, about 6 minutes. Add steak and season with more salt and pepper. Cook, stirring occasionally, about 3 minutes. Stir in Italian seasonings.
3. Place one piece of provolone at the bottom of each baked pepper half. Add steak mixture and top with another piece of provolone.
4. Broil until golden, about 3 minutes. Garnish before serving.

## Grid

```yaml
setup:
  - Preheat oven to 325°F
parts:
  - ingredients:
      - peppers: 4 bell peppers
      - oil: 1 Tbsp vegetable oil
      - onion: Onion
      - mushrooms: 16 oz cremini mushrooms, sliced (optional)
      - salt_pepper: Kosher salt and black pepper
      - steak: 1 lb beef sirloin steak, thinly sliced
      - more_salt_pepper: More salt and pepper
      - italian: 2 tsp Italian seasoning
      - provolone: 16 slices provolone cheese
      - parsley: Fresh parsley, chopped, for garnish
      - green_onions: Green onions, sliced, for garnish
    steps:
      - id: bake
        do: Bake in a large baking dish until tender, about 20 min
        with: [peppers]
      - id: soften
        do: Heat oil in a large skillet over medium-high; cook until soft, about 6 min
        with: [oil, onion, mushrooms, salt_pepper]
      - id: steak_in
        do: Add; cook about 3 min, stirring occasionally
        with: [soften, steak, more_salt_pepper]
      - id: filling
        do: Stir in
        with: [steak_in, italian]
      - id: fill
        do: Put a slice in each pepper half; add steak mixture; top with another slice
        with: [bake, provolone, filling]
      - do: Broil until golden, about 3 min; garnish
        with: [fill, parsley, green_onions]
```

---

Subcategory: Stuffed Peppers
Tags: beef, oven, stovetop, savory, warm, keto
