# Streusel Cake

![Streusel Cake](<Streusel Cake.jpg>)

from Betty Crocker

**Serves:** 12 · **Prep:** 20 min · **Cook:** 1 hr · **Total:** 1 hr 20 min

## Ingredients

### Cake

- 2 cups all purpose flour
- 1/3 cup butter softened
- 1 cup sugar
- 1 cup milk
- 3 tsp baking powder
- 1 egg
- 1 tsp salt

### Streusel Topping

- 1/2 cup chopped nuts (optional)
- 1/2 tsp ground cinnamon
- 1/3 cup packed brown sugar
- 3 Tb firm butter
- 1/4 cup all purpose flour

## Directions

1. Preheat oven to 350.
2. Mix dry cake ingredients, then add butter, milk and egg. Stir well.
3. Pour cake batter into a greased 9x13 baking pan.
4. In a separate bowl mix streusel ingredients. Shake streusel over cake batter evenly then gently swirl into batter with knife.
5. Bake for 35-40 minutes – knife or toothpick inserted in middle will come out clean when done.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Grease a 9x13 baking pan
parts:
  - title: Streusel topping
    id: streusel
    ingredients:
      - nuts: 1/2 cup chopped nuts (optional)
      - cinnamon: 1/2 tsp ground cinnamon
      - brown_sugar: 1/3 cup packed brown sugar
      - butter: 3 Tbsp firm butter
      - flour: 1/4 cup all-purpose flour
    steps:
      - do: Mix in a separate bowl
        with: [nuts, cinnamon, brown_sugar, butter, flour]
  - title: Cake
    ingredients:
      - flour: 2 cups all-purpose flour
      - sugar: 1 cup sugar
      - baking_powder: 3 tsp baking powder
      - salt: 1 tsp salt
      - butter: 1/3 cup butter, softened
      - milk: 1 cup milk
      - egg: 1 egg
    steps:
      - id: dry
        do: Mix
        with: [flour, sugar, baking_powder, salt]
      - id: batter
        do: Add; stir well; pour into the pan
        with: [dry, butter, milk, egg]
      - id: swirl
        do: Shake evenly over the batter; swirl in gently with a knife
        with: [batter, streusel]
      - do: Bake 35–40 min until a toothpick comes out clean
        with: [swirl]
```

---

Subcategory: Baked Goods
Tags: vegetarian, oven, sweet, warm
