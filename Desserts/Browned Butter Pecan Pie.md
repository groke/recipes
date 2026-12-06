# Browned Butter Pecan Pie

![Browned Butter Pecan Pie](<Browned Butter Pecan Pie.jpg>)

**Serves:** 8 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 1 hr

**Source:** <http://www.bettycrocker.com/recipes/browned-butter-pecan-pie/da563fc0-19da-4a4c-ae3a-04f15b8ba5af>

## Ingredients

- 1/2 cup butter do not use margarine
- 1 cup sugar
- 1 cup light corn syrup
- 1 teaspoon vanilla bean paste or vanilla
- 1/4 teaspoon salt
- 4 eggs beaten
- 1 Pillsbury™ refrigerated pie crust softened as directed on box
- 1 1/4 cups pecan halves

## Directions

1. In 2-quart saucepan, melt butter over medium heat, stirring frequently. Cook 2 to 5 minutes, stirring often, until butter stops foaming and browned bits form at bottom of pan. Stir in sugar and corn syrup. Cook over low heat 15 to 18 minutes, stirring frequently, until sugar is dissolved. Cool 1 hour. Add vanilla bean paste, salt and eggs; beat with wire whisk until well blended.
2. Heat oven to 325°F. Place pie crust in 9-inch glass pie plate as directed on box for One-Crust Filled Pie. Pour filling into crust-lined plate. Arrange pecan halves in concentric circles on top of filling. With fork, gently press pecans into filling to glaze, keeping pecans in circular pattern.
3. Bake 50 to 55 minutes or until filling is set and crust is golden brown. Cover crust edge with strips of foil after 40 minutes to prevent excessive browning. Cool completely on cooling rack, 3 to 4 hours, before slicing.
4. In 2-quart saucepan, melt butter over medium heat, stirring frequently. Cook 2 to 5 minutes, stirring often, until butter stops foaming and browned bits form at bottom of pan. Stir in sugar and corn syrup. Cook over low heat 15 to 18 minutes, stirring frequently, until sugar is dissolved. Cool 1 hour. Add vanilla bean paste, salt and eggs; beat with wire whisk until well blended.
5. Heat oven to 325°F. Place pie crust in 9-inch glass pie plate as directed on box for One-Crust Filled Pie. Pour filling into crust-lined plate. Arrange pecan halves in concentric circles on top of filling. With fork, gently press pecans into filling to glaze, keeping pecans in circular pattern.
6. Bake 50 to 55 minutes or until filling is set and crust is golden brown. Cover crust edge with strips of foil after 40 minutes to prevent excessive browning. Cool completely on cooling rack, 3 to 4 hours, before slicing.

## Grid

```yaml
setup:
  - Heat oven to 325°F
parts:
  - ingredients:
      - butter: 1/2 cup butter (not margarine)
      - sugar: 1 cup sugar
      - corn_syrup: 1 cup light corn syrup
      - vanilla: 1 tsp vanilla bean paste or vanilla
      - salt: 1/4 tsp salt
      - eggs: 4 eggs, beaten
      - crust: 1 Pillsbury refrigerated pie crust, softened as on box
      - pecans: 1 1/4 cups pecan halves
    steps:
      - id: brown
        do: Melt in a 2-quart saucepan, medium heat; cook 2–5 min, stirring, until foaming stops and brown bits form
        with: [butter]
      - id: dissolve
        do: Stir in; cook on low 15–18 min, stirring often, until sugar dissolves; cool 1 hr
        with: [brown, sugar, corn_syrup]
      - id: filling
        do: Add; whisk until well blended
        with: [dissolve, vanilla, salt, eggs]
      - id: fill
        do: Pour filling into crust in a 9-inch glass pie plate; arrange pecans in circles on top and press in gently with a fork
        with: [filling, crust, pecans]
      - do: Bake 50–55 min until set and golden (foil on crust edge after 40 min); cool completely, 3–4 hr
        with: [fill]
```

---

Subcategory: Pies
