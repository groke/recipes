# Gold Cake

“Grandma Chris's Lemon and Gold cakes were always on hand in the pantry. These two cakes stay fresh and moist for days ! The Gold Cake rarely had frosting.” Per Theresa Belli Emerson

**Serves:** 1 · **Prep:** 15 min · **Cook:** 1 hr · **Total:** 1 hr 15 min

## Ingredients

- 3/4 cup butter
- 1 cup milk
- 2 cups sugar
- 3 cups flour
- 10 egg yolks
- 3 tsp baking powder
- 1 tsp vanilla

## Directions

1. Blend butter and sugar. Add egg yolks, vanilla, and milk. In separate bowl blend flour and baking powder. Add flour mix to first ingredients. Mix to a firm batter. Bake at 350 in an oven tube pan or cake pan for 1 hour. No frosting needed.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
notes:
  - No frosting needed.
parts:
  - ingredients:
      - butter: 3/4 cup butter
      - sugar: 2 cups sugar
      - yolks: 10 egg yolks
      - vanilla: 1 tsp vanilla
      - milk: 1 cup milk
      - flour: 3 cups flour
      - bp: 3 tsp baking powder
    steps:
      - id: cream
        do: Blend
        with: [butter, sugar]
      - id: wet
        do: Add
        with: [cream, yolks, vanilla, milk]
      - id: dry
        do: Blend in a separate bowl
        with: [flour, bp]
      - id: batter
        do: Add; mix to a firm batter
        with: [wet, dry]
      - do: Bake in a tube pan or cake pan 350°F 1 hr
        with: [batter]
```

---

Subcategory: Cakes
Tags: vegetarian, oven, sweet, make-ahead
