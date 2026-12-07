# Baked Bacon

**Cuisine:** American · **Serves:** 1 · **Prep:** 10 min · **Cook:** 35 min · **Total:** 45 min

## Ingredients

- 2 lbs THICK-SLICED bacon

## Directions

1. Set oven racks to just above and just below the most centered position. Preheat oven to 400 degrees.
2. Cut two pieces of parchment paper, each large enough to completely cover a cookie sheet and have two inches of excess on all sides. This will hold most or all the bacon grease to make cleanup a lot easier.
3. Cover the lined cookie sheets with strips of bacon, no need to leave space between strips but avoid overlapping.
4. Bake BOTH sheets at the SAME time for 20 minutes, then switch the cookie sheets. Bake for 15 more minutes. Immediately remove bacon strips onto a plate lined with paper towels. Allow the bacon grease to cool and coagulate before discarding.
5. *For only ONE sheet of bacon, place sheet in center-most oven rack position and reduce time to 25 minutes total.
6. *If NOT using THICK-SLICED bacon, reduce time to 15 minutes.

## Grid

```yaml
setup:
  - Set oven racks just above and just below center
  - Preheat oven to 400°F
  - Line two cookie sheets with parchment, 2 inches of overhang on all sides
notes:
  - The parchment holds most of the grease, so cleanup is easy. Let the grease cool and set before discarding.
  - For only one sheet, use the center rack and bake 25 min total.
  - If the bacon is not thick-sliced, reduce the time to 15 min.
parts:
  - ingredients:
      - bacon: 2 lbs thick-sliced bacon
    steps:
      - id: arrange
        do: Cover the sheets with strips; touching is fine, no overlapping
        with: [bacon]
      - id: bake
        do: Bake both sheets 20 min; switch sheets; bake 15 min more
        with: [arrange]
      - do: Move at once to a paper-towel-lined plate
        with: [bake]
```

---

Subcategory: Meat and Seafood
Tags: pork, oven, savory, warm
