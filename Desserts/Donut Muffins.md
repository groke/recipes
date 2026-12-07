# Donut Muffins

![Donut Muffins](<Donut Muffins.jpg>)

**Serves:** 24 · **Prep:** 30 min · **Cook:** 15 min · **Total:** 45 min

**Source:** <http://allrecipes.com/recipe/214651/donut-muffins/>

## Ingredients

- 1/2 cup white sugar
- 1/4 cup margarine melted
- 3/4 teaspoon ground nutmeg
- 1/2 cup milk
- 1 teaspoon baking powder
- 1 cup all-purpose flour
- 1/4 cup margarine melted
- 1/2 cup white sugar
- 1 teaspoon ground cinnamon

## Directions

1. Preheat oven to 375 degrees F (190 degrees C). Grease 24 mini-muffin cups.
2. Mix 1/2 cup sugar, 1/4 cup margarine, and nutmeg in a large bowl. Stir in the milk, then mix in the baking powder and flour until just combined. Fill the prepared mini muffin cups about half full.
3. Bake in the preheated oven until the tops are lightly golden, 15 to 20 minutes.
4. While muffins are baking, place 1/4 cup of melted margarine in a bowl. In a separate bowl, mix together 1/2 cup of sugar with the cinnamon. Remove muffins from their cups, dip each muffin in the melted margarine, and roll in the sugar-cinnamon mixture. Let cool and serve.

## Grid

```yaml
setup:
  - Preheat oven to 375°F
  - Grease 24 mini-muffin cups
parts:
  - ingredients:
      - sugar: 1/2 cup white sugar
      - margarine: 1/4 cup margarine, melted
      - nutmeg: 3/4 tsp ground nutmeg
      - milk: 1/2 cup milk
      - powder: 1 tsp baking powder
      - flour: 1 cup all-purpose flour
      - dip_margarine: 1/4 cup margarine, melted
      - dip_sugar: 1/2 cup white sugar
      - cinnamon: 1 tsp ground cinnamon
    steps:
      - id: cream
        do: Mix in a large bowl
        with: [sugar, margarine, nutmeg]
      - id: wet
        do: Stir in
        with: [cream, milk]
      - id: batter
        do: Mix in until just combined
        with: [wet, powder, flour]
      - id: bake
        do: Fill cups half full; bake 375°F 15–20 min until tops are lightly golden
        with: [batter]
      - id: cinnamon_sugar
        do: Mix in a separate bowl
        with: [dip_sugar, cinnamon]
      - do: Remove from cups; dip each in margarine, roll in cinnamon sugar; let cool
        with: [bake, dip_margarine, cinnamon_sugar]
```

---

Subcategory: Desserts - Other
Tags: vegetarian, oven, quick, sweet, warm
