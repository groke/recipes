# Lemon Cake

Moist, refreshing cake with glaze instead of frosting. Great for potlucks, funerals, and parties.

**Serves:** 12 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 package Duncan Hines yellow cake mix
- 3/4 cup water
- 1 package lemon Jell-O mix
- 2 cups powdered sugar
- 4 eggs
- 2 lemons juiced
- 3/4 cup Oil

## Directions

1. Stir jell-o mix into cake mix. Add eggs, oil, and water. Mix on medium speed for 4 minutes. Pour into well-greased 9x13 cake pan. Bake at 325 for 45 minutes. Remove from oven and let cool for 10 minutes. Mix powdered sugar and lemon juice to create a glaze. Using a fork, poke holes throughout the top of the cake. Pour glaze evenly over the cake. Serve. Refrigerate leftovers for up to five days.

## Grid

```yaml
setup:
  - Preheat oven to 325°F
  - Grease a 9x13 cake pan well
notes:
  - Refrigerate leftovers for up to five days.
parts:
  - title: Cake
    ingredients:
      - jello: 1 package lemon Jell-O mix
      - cake_mix: 1 package Duncan Hines yellow cake mix
      - eggs: 4 eggs
      - oil: 3/4 cup oil
      - water: 3/4 cup water
    steps:
      - id: stir
        do: Stir together
        with: [jello, cake_mix]
      - id: batter
        do: Add; mix on medium 4 min
        with: [stir, eggs, oil, water]
      - id: bake
        do: Pour into the pan; bake 325°F 45 min
        with: [batter]
      - id: poke
        do: Cool 10 min; poke holes all over the top with a fork
        with: [bake]
      - do: Pour the glaze evenly over the cake
        with: [poke, glaze]
  - title: Glaze
    id: glaze
    ingredients:
      - sugar: 2 cups powdered sugar
      - lemon: Juice of 2 lemons
    steps:
      - do: Mix
        with: [sugar, lemon]
```

---

Subcategory: Cakes
Tags: vegetarian, oven, sweet, make-ahead
