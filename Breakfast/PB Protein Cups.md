# PB Protein Cups

Both a dessert and a post workout treat

**Serves:** 4 · **Prep:** 10 min · **Cook:** 11 hr 50 min · **Total:** 12 hr

## Ingredients

- 1 1/3 cup Oats
- 2 servings Protein powder
- 4 tsp Ground Flaxseed
- 3/4 cup Powdered Peanut Butter
- 2 cups Almond Milk

### Topping for Each

- 1/4 Banana
- 1 tsp Mini Chocolate Chips
- 1 tsp Buckeye Brownie PB

## Directions

1. Mix ingredients, put into disposable cups and refrigerate overnight to thicken. Then add toppings.

## Grid

```yaml
parts:
  - ingredients:
      - oats: 1 1/3 cup oats
      - protein: 2 servings protein powder
      - flax: 4 tsp ground flaxseed
      - pb_powder: 3/4 cup powdered peanut butter
      - almond_milk: 2 cups almond milk
      - banana: 1/4 banana per cup
      - chips: 1 tsp mini chocolate chips per cup
      - buckeye_pb: 1 tsp Buckeye Brownie PB per cup
    steps:
      - id: mix
        do: Mix; put into disposable cups
        with: [oats, protein, flax, pb_powder, almond_milk]
      - id: chill
        do: Refrigerate overnight to thicken
        with: [mix]
      - do: Top each cup
        with: [chill, banana, chips, buckeye_pb]
```

---

Subcategory: Cereals
Tags: vegetarian, no-cook, sweet, cold, make-ahead
