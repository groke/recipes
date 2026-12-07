# No Bake Chocolate Lasagna

**Serves:** 1 · **Prep:** 20 min · **Cook:** 1 hr · **Total:** 1 hr 20 min

## Ingredients

- 1 package regular Oreo cookies (~ 36)
- 6 Tablespoon butter melted
- 1- 8 ounce package cream cheese softened
- 1/4 cup sugar
- 2 Tablespoons cold milk
- 1 12 ounce tub Cool Whip divided
- 2 3.9 ounce packages Chocolate Instant Pudding.
- 3 1/4 cups cold milk
- 1 1/2 cups mini chocolate chips

## Directions

1. Crush 36 Oreo cookies into fine crumbs.
2. Stir in 6 tablespoons melted butter.
3. Press crumbs into the bottom of a 9 x 13 inch baking dish . Place the pan in the refrigerator while you work on the additional layers.
4. Mix the cream cheese with a mixer until light and fluffy. Add in 2 Tablespoons of milk, and sugar, mix well. Stir in 1 1/4 cups Cool Whip. Spread this mixture over the crust.
5. In a bowl, combine chocolate instant pudding with 3 and 1/4 cups cold milk. Whisk for several minutes until the pudding starts to thicken. Use a spatula to spread the mixture over the previous cream cheese layer.
6. Allow the dessert to rest for about 5 minutes so that the pudding can firm up further.
7. Spread the remaining Cool Whip over the top. Sprinkle mini chocolate chips evenly over the top. Place in the freezer for 1 hour, or the refrigerator for 4 hours before serving.

## Grid

```yaml
parts:
  - ingredients:
      - oreos: 1 package regular Oreo cookies (~36)
      - butter: 6 Tbsp butter, melted
      - cream_cheese: 1 (8 oz) package cream cheese, softened
      - milk_small: 2 Tbsp cold milk
      - sugar: 1/4 cup sugar
      - cool_whip: 1 1/4 cups Cool Whip (from a 12 oz tub)
      - pudding: 2 (3.9 oz) packages chocolate instant pudding
      - milk: 3 1/4 cups cold milk
      - cool_whip_rest: Rest of the Cool Whip
      - chips: 1 1/2 cups mini chocolate chips
    steps:
      - id: crumbs
        do: Crush into fine crumbs
        with: [oreos]
      - id: crust
        do: Stir in; press into a 9x13 dish; refrigerate
        with: [crumbs, butter]
      - id: beat
        do: Beat with a mixer until light and fluffy
        with: [cream_cheese]
      - id: cream_layer
        do: Mix in well, then stir in the Cool Whip
        with: [beat, milk_small, sugar, cool_whip]
      - id: pudding_layer
        do: Whisk several minutes until it starts to thicken
        with: [pudding, milk]
      - id: layers
        do: Spread the cream cheese layer over the crust, then the pudding over that; rest 5 min
        with: [crust, cream_layer, pudding_layer]
      - do: Spread on top; sprinkle with chips; freeze 1 hour or refrigerate 4 hours
        with: [layers, cool_whip_rest, chips]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, no-cook, sweet, cold, make-ahead
