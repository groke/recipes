# Molten Chocolate Cake

![Molten Chocolate Cake](<Molten Chocolate Cake.jpg>)

Decadent, rich chocolate cake with a saucy center

**Cuisine:** American · **Serves:** 4 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 4 squares semi-sweet baking chocolate
- 2 whole egg yolks
- 1/2 cup Butter
- 6 Tbsp Flour
- 1 cup Powdered sugar
- 2 whole Eggs
- 2 cups real whipping cream
- 2 Tbsp sugar

## Directions

1. Preheat oven to 425 degrees. Grease four small ramekins or custard bowls and place them on a cookie sheet.
2. In a large bowl, microwave chocolate and butter for 1 minute or until butter is melted. Whisk until chocolate is also melted. Stir in powdered sugar until well blended. Whisk in eggs and egg yolks. Stir in flour. Divide batter between cups evenly.
3. Bake 11 minutes, until sides are firm. DO NOT OVERBAKE. Let stand one minute. Invert cakes onto a dessert plate and top with Whipped Topping, cool whip, or ice cream.
4. Whipped Topping: Use an electric mixer to whip whipping cream and sugar until stiff, will take several minutes.

## Grid

```yaml
setup:
  - Preheat oven to 425°F
  - Grease four small ramekins; set them on a cookie sheet
notes:
  - Cool Whip or ice cream can replace the whipped topping.
parts:
  - title: Whipped topping
    id: topping
    ingredients:
      - cream: 2 cups whipping cream
      - sugar: 2 Tbsp sugar
    steps:
      - do: Whip with an electric mixer until stiff (several minutes)
        with: [cream, sugar]
  - title: Cake
    ingredients:
      - chocolate: 4 squares semisweet baking chocolate
      - butter: 1/2 cup butter
      - powdered_sugar: 1 cup powdered sugar
      - eggs: 2 eggs
      - yolks: 2 egg yolks
      - flour: 6 Tbsp flour
    steps:
      - id: melt
        do: Microwave in a large bowl 1 min until butter melts; whisk until chocolate melts
        with: [chocolate, butter]
      - id: eggs_in
        do: Stir in sugar until blended; whisk in eggs and yolks
        with: [melt, powdered_sugar, eggs, yolks]
      - id: batter
        do: Stir in; divide among the ramekins
        with: [eggs_in, flour]
      - id: bake
        do: Bake 11 min until sides are firm (don't overbake); stand 1 min; invert onto plates
        with: [batter]
      - do: Top
        with: [bake, topping]
```

---

Subcategory: Cakes
Tags: vegetarian, oven, quick, sweet, warm
