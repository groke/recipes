# Deanna's Zucchini Bread

**Serves:** 1 · **Prep:** 15 min · **Cook:** 1 hr · **Total:** 1 hr 15 min

## Ingredients

- 2 cups grated zucchini
- 3 cups flour
- 2 1/4 cups sugar
- 3 tsp cinnamon
- 1 cup butter
- 1 tsp baking soda
- 3 beaten eggs
- 1/2 tsp baking powder
- 1/2 tsp salt

## Directions

1. Mix all together. Pour into 2 well-greased loaf pans. Bake at 325 for 1 hour.

## Grid

```yaml
setup:
  - Preheat oven to 325°F
  - Grease 2 loaf pans well
parts:
  - ingredients:
      - zucchini: 2 cups grated zucchini
      - flour: 3 cups flour
      - sugar: 2 1/4 cups sugar
      - cinnamon: 3 tsp cinnamon
      - butter: 1 cup butter
      - soda: 1 tsp baking soda
      - eggs: 3 eggs, beaten
      - powder: 1/2 tsp baking powder
      - salt: 1/2 tsp salt
    steps:
      - id: mix
        do: Mix all together
        with: [zucchini, flour, sugar, cinnamon, butter, soda, eggs, powder, salt]
      - do: Pour into the pans; bake 325°F 1 hr
        with: [mix]
```

---

Subcategory: Zucchini Bread
Tags: vegetarian, oven, sweet
