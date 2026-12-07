# Libby's Famous Pumpkin Pie

traditional American pie for Thanksgiving and Christmas

**Cuisine:** American · **Serves:** 16 · **Prep:** 20 min · **Cook:** 1 hr · **Total:** 1 hr 20 min

## Ingredients

- 1 1/2 cups Granulated sugar
- 1 tsp Salt
- 2 tsp ground cinnamon
- 1 tsp ground ginger
- 1/2 tsp ground cloves
- 4 large Eggs
- 29 oz Libby's canned pumpkin
- 24 oz (2, 12oz cans) Carnation evaporated milk
- 2 9 in unbaked, deep-dish pie shells (4 cup volume)

## Directions

1. Mix sugar, salt, and spices in a small bowl.
2. Beat eggs in a large mixing bowl. Stir in pumpkin and sugar-spice mixture. Gradually add evaporated milk.
3. Pour into pie shells.
4. Bake in preheated 425 degree F oven for 15 minutes.
5. Reduce temperature to 350 degrees F; bake for 40-50 minutes or until a knife inserted near the center comes out clean.
6. Cool on wire racks for 2 hours. Serve immediately or refrigerate.
7. Note: Do not freeze pie as this will cause the crust to separate from the filling.
8. 3 1/2 tsp pumpkin pie spice may be substituted for the cinnamon, ginger, and cloves, however, the taste will be slightly different.

## Grid

```yaml
setup:
  - Preheat oven to 425°F
notes:
  - Don't freeze the pie; it makes the crust separate from the filling.
  - 3 1/2 tsp pumpkin pie spice can replace the cinnamon, ginger and cloves, though the taste will be slightly different.
parts:
  - ingredients:
      - sugar: 1 1/2 cups granulated sugar
      - salt: 1 tsp salt
      - cinnamon: 2 tsp ground cinnamon
      - ginger: 1 tsp ground ginger
      - cloves: 1/2 tsp ground cloves
      - eggs: 4 large eggs
      - pumpkin: 29 oz Libby's canned pumpkin
      - evap: 24 oz (2 × 12 oz cans) evaporated milk
      - shells: 2 unbaked 9-inch deep-dish pie shells
    steps:
      - id: spice
        do: Mix in a small bowl
        with: [sugar, salt, cinnamon, ginger, cloves]
      - id: beat
        do: Beat in a large bowl
        with: [eggs]
      - id: filling
        do: Stir in
        with: [beat, pumpkin, spice]
      - id: milk
        do: Gradually add
        with: [filling, evap]
      - id: bake
        do: Pour into shells; bake 425°F 15 min, then 350°F 40–50 min until a knife near the center comes out clean
        with: [milk, shells]
      - do: Cool on wire racks 2 hr; serve or refrigerate
        with: [bake]
```

---

Subcategory: Pies
Tags: vegetarian, oven, sweet, cold
