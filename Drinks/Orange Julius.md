# Orange Julius

![Orange Julius](<Orange Julius.jpg>)

Orange juice with a hint of vanilla gives this smoothie a delightful flavor.

**Cuisine:** American · **Serves:** 4 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 2/3 cup orange juice frozen concentrate
- 1 cup milk
- 1 cup Ice water
- 1/2 cup Sugar
- 1 teaspoon Vanilla
- 12 Ice cubes

## Directions

1. Mix in blender orange juice frozen concentrate, milk, ice water, sugar, and vanilla and blend until smooth. Add ice cubes and blend until smooth. Enjoy

## Grid

```yaml
parts:
  - ingredients:
      - oj: 2/3 cup frozen orange juice concentrate
      - milk: 1 cup milk
      - water: 1 cup ice water
      - sugar: 1/2 cup sugar
      - vanilla: 1 tsp vanilla
      - ice: 12 ice cubes
    steps:
      - id: blend
        do: Blend until smooth
        with: [oj, milk, water, sugar, vanilla]
      - do: Add; blend until smooth
        with: [blend, ice]
```

---

Subcategory: Smoothies
Tags: vegetarian, no-cook, quick, sweet, cold
