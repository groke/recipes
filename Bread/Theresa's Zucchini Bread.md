# Theresa's Zucchini Bread

**Serves:** 1 · **Prep:** 15 min · **Cook:** 1 hr · **Total:** 1 hr 15 min

## Ingredients

- 2 cups shredded zucchini
- 1 tsp vanilla
- 2 cups sugar
- 1 cup vegetable oil
- 3 eggs
- 3 cups flour
- 2 tsp baking soda
- 3 tsp cinnamon
- 1 tsp salt
- 2 tsp baking powder
- 1/2 cup nuts (opt)

## Directions

1. Mix all. Bake at 325 for 1 hour in a greased loaf pan. Makes 2 loaves.

## Grid

```yaml
setup:
  - Preheat oven to 325°F
  - Grease loaf pans
notes:
  - Makes 2 loaves.
parts:
  - ingredients:
      - zucchini: 2 cups shredded zucchini
      - vanilla: 1 tsp vanilla
      - sugar: 2 cups sugar
      - oil: 1 cup vegetable oil
      - eggs: 3 eggs
      - flour: 3 cups flour
      - soda: 2 tsp baking soda
      - cinnamon: 3 tsp cinnamon
      - salt: 1 tsp salt
      - powder: 2 tsp baking powder
      - nuts: 1/2 cup nuts (optional)
    steps:
      - id: mix
        do: Mix all
        with: [zucchini, vanilla, sugar, oil, eggs, flour, soda, cinnamon, salt, powder, nuts]
      - do: Bake 325°F 1 hr
        with: [mix]
```

---

Subcategory: Zucchini Bread
Tags: vegetarian, oven, sweet
