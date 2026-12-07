# Waffles

![Waffles](<Waffles.jpg>)

**Serves:** 7 · **Prep:** 20 min · **Cook:** 30 min · **Total:** 20 min

**Source:** <http://allrecipes.com/recipe/22180/waffles-i/>

## Ingredients

- 3 eggs
- 3 cups all-purpose flour
- 2 3/4 cups milk
- 3/4 cup vegetable oil
- 1 1/2 tablespoon white sugar
- 2 tablespoons baking powder
- 1/4 teaspoon salt
- 1/2 teaspoon vanilla extract

## Directions

1. Preheat waffle iron. Beat eggs in large bowl with hand beater until fluffy. Beat in flour, milk, vegetable oil, sugar, baking powder, salt and vanilla, just until smooth.
2. Spray preheated waffle iron with non-stick cooking spray. Pour 3/4 cup mix onto hot waffle iron. Cook until golden brown. Serve hot.

## Grid

```yaml
setup:
  - Preheat waffle iron
parts:
  - ingredients:
      - eggs: 3 eggs
      - flour: 3 cups all-purpose flour
      - milk: 2 3/4 cups milk
      - oil: 3/4 cup vegetable oil
      - sugar: 1 1/2 Tbsp white sugar
      - baking_powder: 2 Tbsp baking powder
      - salt: 1/4 tsp salt
      - vanilla: 1/2 tsp vanilla extract
      - spray: Non-stick cooking spray
    steps:
      - id: beat
        do: Beat in a large bowl with a hand beater until fluffy
        with: [eggs]
      - id: batter
        do: Beat in just until smooth
        with: [beat, flour, milk, oil, sugar, baking_powder, salt, vanilla]
      - do: Spray the iron; pour in 3/4 cup batter; cook until golden brown; serve hot
        with: [batter, spray]
```

---

Subcategory: Waffles
Tags: vegetarian, quick, sweet, warm
