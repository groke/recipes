# Peanut Butter Rice Crispy Bars

**Serves:** 20 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 cup sugar
- 1 cup light corn syrup
- 1 cup Peanut butter
- 5 1/2 cups rice crispies
- 1 bag Chocolate chips

## Directions

1. Add sugar and syrup to a large saucepan. Bring to a gentle boil; just enough to dissolve sugar completely. Do not over cook as the bars will get hard. When runny, remove from heat. Add peanut butter, stir in completely. Stir and add rice crispies slowly, mixing completely. Pour into 9 x 13 cake pan (sprayed with nonstick spray). Let cool 30 minutes. Pour melted chocolate chips on top.
2. Alternatively can use half chocolate chips and half butterscotch chips

## Grid

```yaml
setup:
  - Spray a 9x13 pan with nonstick spray
notes:
  - Don't overcook the syrup, or the bars will get hard.
  - You can use half chocolate chips and half butterscotch chips.
parts:
  - ingredients:
      - sugar: 1 cup sugar
      - corn_syrup: 1 cup light corn syrup
      - peanut_butter: 1 cup peanut butter
      - cereal: 5 1/2 cups rice crispies
      - chips: 1 bag chocolate chips
    steps:
      - id: syrup
        do: Bring to a gentle boil in a large saucepan, just until the sugar dissolves; remove from heat
        with: [sugar, corn_syrup]
      - id: pb
        do: Stir in completely
        with: [syrup, peanut_butter]
      - id: mix
        do: Stir in slowly, mixing completely
        with: [pb, cereal]
      - id: pan
        do: Pour into the pan; cool 30 min
        with: [mix]
      - id: melt
        do: Melt
        with: [chips]
      - do: Pour over the top
        with: [pan, melt]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, stovetop, sweet
