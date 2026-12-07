# Simple Corn Bread

![Simple Corn Bread](<Simple Corn Bread.jpg>)

from Where's Mom Now That I Need Her

**Serves:** 8 · **Prep:** 10 min · **Cook:** 20 min · **Total:** 30 min

## Ingredients

- 1 cup yellow cornmeal
- 1/2 tsp salt
- 1 cup All purpose flour
- 1 egg, beaten
- 1/4 cup granulated sugar
- 1 cup milk
- 4 tsp baking powder
- 1/4 cup cooking oil

## Directions

1. Mix all ingredients until well blended. Pour into greased 8x8 baking pan. Bake at 425 for 20 minutes or until light golden color. Knife inserted in center will come out clean when finished.

## Grid

```yaml
setup:
  - Preheat oven to 425°F
  - Grease an 8x8 baking pan
parts:
  - ingredients:
      - cornmeal: 1 cup yellow cornmeal
      - salt: 1/2 tsp salt
      - flour: 1 cup all-purpose flour
      - egg: 1 egg, beaten
      - sugar: 1/4 cup granulated sugar
      - milk: 1 cup milk
      - powder: 4 tsp baking powder
      - oil: 1/4 cup cooking oil
    steps:
      - id: mix
        do: Mix until well blended
        with: [cornmeal, salt, flour, egg, sugar, milk, powder, oil]
      - do: Pour into the pan; bake 425°F 20 min until light golden and a knife in the center comes out clean
        with: [mix]
```

---

Subcategory: Baked Goods
Tags: vegetarian, oven, quick, sweet, warm
