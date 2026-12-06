# Lemon Cheesecake

![Lemon Cheesecake](<Lemon Cheesecake.jpg>)

Great Cake, crust is only okay

**Serves:** 16 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 1 hr

**Source:** <http://www.bettycrocker.com/recipes/lemon-cheesecake/31c131c9-7d32-4670-a0bb-1fc1fdad203f>

## Ingredients

- 1 box Betty Crocker™ SuperMoist™ yellow cake mix
- 1/4 cup vegetable oil
- 1 egg
- 1 teaspoon grated lemon peel
- 2 packages (8 oz each) cream cheese softened
- 3/4 cup sugar
- 3 containers (3.5 oz each) lemon pudding (from 4-pack container
- 1/2 cup sour cream
- 3 eggs
- 2 cups frozen (thawed) whipped topping

## Directions

1. Heat oven to 300°F. Spray bottom and side of 10-inch springform pan with baking spray with flour. Wrap foil around outside of pan to catch drips. Reserve 1/4 cup of the cake mix; set aside. In large bowl, beat remaining cake mix, oil, 1 egg and lemon peel with electric mixer on low speed until crumbly. Press in bottom and 1 inch up side of pan.
2. In same large bowl, beat reserved cake mix, the cream cheese, sugar, pudding and sour cream on medium speed until smooth and creamy. Beat in 3 eggs, one at a time, until mixed. Pour over crust.
3. Bake 1 hour 20 minutes to 1 hour 35 minutes or until edges are set but center of cheesecake jiggles slightly when moved. Turn oven off; open oven door at least 4 inches. Leave cheesecake in oven 30 minutes longer.
4. Remove cheesecake from oven; place on cooling rack. Without releasing side of pan, run knife around edge of pan to loosen cheesecake. Cool in pan on cooling rack 30 minutes. Cover loosely; refrigerate 4 hours or overnight. Remove side of pan before serving. Pipe or spoon whipped topping around outside edge of cheesecake. Store covered in refrigerator.
5. Heat oven to 300°F. Spray bottom and side of 10-inch springform pan with baking spray with flour. Wrap foil around outside of pan to catch drips. Reserve 1/4 cup of the cake mix; set aside. In large bowl, beat remaining cake mix, oil, 1 egg and lemon peel with electric mixer on low speed until crumbly. Press in bottom and 1 inch up side of pan.
6. In same large bowl, beat reserved cake mix, the cream cheese, sugar, pudding and sour cream on medium speed until smooth and creamy. Beat in 3 eggs, one at a time, until mixed. Pour over crust.
7. Bake 1 hour 20 minutes to 1 hour 35 minutes or until edges are set but center of cheesecake jiggles slightly when moved. Turn oven off; open oven door at least 4 inches. Leave cheesecake in oven 30 minutes longer.
8. Remove cheesecake from oven; place on cooling rack. Without releasing side of pan, run knife around edge of pan to loosen cheesecake. Cool in pan on cooling rack 30 minutes. Cover loosely; refrigerate 4 hours or overnight. Remove side of pan before serving. Pipe or spoon whipped topping around outside edge of cheesecake. Store covered in refrigerator.

## Grid

```yaml
setup:
  - Heat oven to 300°F
  - Spray bottom and side of a 10-inch springform pan with baking spray with flour; wrap foil around the outside
notes:
  - Store covered in the refrigerator.
parts:
  - title: Crust
    id: crust
    ingredients:
      - cake_mix: 1 box yellow cake mix, minus 1/4 cup
      - oil: 1/4 cup vegetable oil
      - egg: 1 egg
      - lemon_peel: 1 tsp grated lemon peel
    steps:
      - id: crumbly
        do: Beat on low until crumbly
        with: [cake_mix, oil, egg, lemon_peel]
      - do: Press in bottom and 1 inch up side of pan
        with: [crumbly]
  - title: Cheesecake
    ingredients:
      - cake_mix_rest: Reserved 1/4 cup cake mix
      - cream_cheese: 2 packages (8 oz each) cream cheese, softened
      - sugar: 3/4 cup sugar
      - pudding: 3 containers (3.5 oz each) lemon pudding
      - sour_cream: 1/2 cup sour cream
      - eggs: 3 eggs
      - topping: 2 cups whipped topping, thawed
    steps:
      - id: beat
        do: Beat on medium until smooth and creamy; beat in eggs one at a time
        with: [cake_mix_rest, cream_cheese, sugar, pudding, sour_cream, eggs]
      - id: pour
        do: Pour over crust
        with: [beat, crust]
      - id: bake
        do: Bake 1 hr 20 min–1 hr 35 min, until edges set but center jiggles slightly; turn oven off, open door 4 inches, leave 30 min
        with: [pour]
      - id: chill
        do: Run a knife around the edge; cool in pan on a rack 30 min; cover loosely, refrigerate 4 hr to overnight
        with: [bake]
      - do: Remove side of pan; pipe or spoon topping around the edge
        with: [chill, topping]
```

---

Subcategory: Cakes
