# Pudding Filled Chocolate Cupcakes with Ganache

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- chocolate cake mix
- 1 small carton heavy whipping cream
- chocolate pudding mix
- crushed oreos
- 1 bag chocolate chips

## Directions

1. Bake cupcakes according to directions. While cupcakes are in the oven, make the pudding according to directions. Refrigerate cupcakes and pudding separately.
2. When the pudding and cupcakes are both cold, put pudding into a piping bag for frosting and fill the cupcakes. Return to refrigerator.
3. Microwave chocolate chips for 20 seconds, then stir. Microwave again for 10 seconds, stir until smooth. Slowly whip in whipping cream with a mixer. At first it will be lumpy, but keep adding the cream. When all combined, refrigerate for 5 to 10 minutes to thicken. Top cupcakes with the ganache. Garnish with crushed oreos if desired.

## Grid

```yaml
parts:
  - ingredients:
      - cake_mix: Chocolate cake mix (plus what the box calls for)
      - pudding: Chocolate pudding mix (plus what the box calls for)
      - chips: 1 bag chocolate chips
      - cream: 1 small carton heavy whipping cream
      - oreos: Crushed Oreos (optional)
    steps:
      - id: bake
        do: Bake cupcakes per the box; refrigerate
        with: [cake_mix]
      - id: make_pudding
        do: Make per the box while cupcakes bake; refrigerate
        with: [pudding]
      - id: fill
        do: When both are cold, pipe pudding into the cupcakes; refrigerate
        with: [bake, make_pudding]
      - id: melt
        do: Microwave 20 sec, stir; 10 sec more, stir until smooth
        with: [chips]
      - id: ganache
        do: Slowly whip in with a mixer (lumpy at first); refrigerate 5–10 min to thicken
        with: [melt, cream]
      - do: Top cupcakes with the ganache; garnish with Oreos if you like
        with: [fill, ganache, oreos]
```

---

Subcategory: Cakes
Tags: vegetarian, oven, stovetop, sweet
