# No Bake Cheesecake

![No Bake Cheesecake](<No Bake Cheesecake.jpg>)

**Serves:** 24 · **Prep:** 30 min · **Cook:** 45 min · **Total:** 45 min

## Ingredients

- 2 1/2 cups graham cracker crumbs
- 6 tablespoons sugar
- 2/3 cup butter melted
- 16 ounces cream cheese at room temperature
- 2 teaspoons vanilla
- 2 cups powdered sugar
- 3 cups whipped cream or topping below
- 1 3/4 cups heavy whipping cream
- 1/2 cup powdered sugar

## Directions

1. Combine crust ingredients in a bowl and stir until well-mixed.
2. Spread the graham cracker mixture in a glass 9x13-inch casserole dish. Use a metal spatula or other flat utensil to press the crust firmly into the dish. Cover and refrigerate while you prepare the filling.
3. To make the cheesecake filling, beat cream cheese, vanilla, and powdered sugar on high until mixed. Add whipped cream and continue to beat on high until light and fluffy, about 2 minutes.
4. Spoon the cheesecake filling over the graham cracker crust. When all of the filling has been dabbed on, use a plastic spatula to spread it evenly. Refrigerate one hour.
5. Top with choice of strawberry jam, cherry pie filling, or chocolate syrup. Store in the refrigerator.
6. *We love to use real whipped cream! To make the 3 cups of whipped cream for this recipe, combine the cream and sugar in a bowl and beat with an electric mixer for a couple minutes, until fluffy and stiff!

## Grid

```yaml
notes:
  - We love to use real whipped cream; the whipped cream part makes the 3 cups this recipe needs.
parts:
  - title: Crust
    id: crust
    ingredients:
      - crumbs: 2 1/2 cups graham cracker crumbs
      - sugar: 6 Tbsp sugar
      - butter: 2/3 cup butter, melted
    steps:
      - id: mix
        do: Stir until well mixed
        with: [crumbs, sugar, butter]
      - do: Press firmly into a glass 9x13 dish; cover and refrigerate
        with: [mix]
  - title: Whipped Cream (or 3 cups whipped topping)
    id: whipped
    ingredients:
      - cream: 1 3/4 cups heavy whipping cream
      - powdered: 1/2 cup powdered sugar
    steps:
      - do: Beat with an electric mixer a couple of minutes until stiff
        with: [cream, powdered]
  - title: Filling
    ingredients:
      - cream_cheese: 16 oz cream cheese, at room temperature
      - vanilla: 2 tsp vanilla
      - powdered: 2 cups powdered sugar
      - topping: Strawberry jam, cherry pie filling, or chocolate syrup
    steps:
      - id: beat
        do: Beat on high until mixed
        with: [cream_cheese, vanilla, powdered]
      - id: fluff
        do: Add; beat on high until light and fluffy, about 2 min
        with: [beat, whipped]
      - id: spread
        do: Spoon over the crust; spread evenly; refrigerate 1 hr
        with: [fluff, crust]
      - do: Top; store in the refrigerator
        with: [spread, topping]
```

---

Subcategory: Cakes
Tags: vegetarian, no-cook, sweet, cold, make-ahead
