# Chocolate Chocolate Chip Muffins

![Chocolate Chocolate Chip Muffins](<Chocolate Chocolate Chip Muffins.jpg>)

**Serves:** 12 · **Prep:** 20 min · **Cook:** 20 min · **Total:** 40 min

## Ingredients

- 2 eggs
- 1 Tbsp baking powder
- 3/4 cup oil
- 1/2 tsp salt
- 1 cup milk
- 3/4 cup sugar
- 1 tsp vanilla extract
- 1 3/4 cups all purpose flour
- 1/4 cup cocoa powder
- 3/4 cup chocolate chips

## Directions

1. Mix eggs, oil, milk, and vanilla. In separate bowl, mix remaining ingredients except chocolate chips. Add all together, add chocolate chips. Pour into muffin cups, filling each one 2/3 full (or standard loaf pan) . Bake at 400 for 20 minutes. Let cool for 5 minutes or less, remove from pan. Makes 2 dozen.

## Grid

```yaml
setup:
  - Preheat oven to 400°F
notes:
  - Makes 2 dozen
parts:
  - ingredients:
      - eggs: 2 eggs
      - oil: 3/4 cup oil
      - milk: 1 cup milk
      - vanilla: 1 tsp vanilla extract
      - flour: 1 3/4 cups all-purpose flour
      - sugar: 3/4 cup sugar
      - cocoa: 1/4 cup cocoa powder
      - baking_powder: 1 Tbsp baking powder
      - salt: 1/2 tsp salt
      - chips: 3/4 cup chocolate chips
    steps:
      - id: wet
        do: Mix
        with: [eggs, oil, milk, vanilla]
      - id: dry
        do: Mix in a separate bowl
        with: [flour, sugar, cocoa, baking_powder, salt]
      - id: combine
        do: Add together
        with: [wet, dry]
      - id: fold
        do: Stir in
        with: [combine, chips]
      - id: bake
        do: Fill muffin cups 2/3 full (or use a standard loaf pan); bake 400°F 20 min
        with: [fold]
      - do: Cool up to 5 min; remove from pan
        with: [bake]
```

---

Subcategory: Muffins
Tags: vegetarian, oven, sweet, warm
