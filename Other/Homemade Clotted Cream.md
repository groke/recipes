# Homemade Clotted Cream

![Homemade Clotted Cream](<Homemade Clotted Cream.jpg>)

**Serves:** 1 · **Prep:** 15 min · **Cook:** 15 min · **Total:** 30 min

**Source:** <http://theviewfromgreatisland.com/how-to-make-clotted-cream/>

## Ingredients

- 2 pints heavy cream (not ultrapasteurized)
- a heavy casserole dish

## Directions

1. set your oven to 180F
2. Pour the cream into the casserole dish. It should come up about 1-3 inches on the side.
3. Set the dish, uncovered, in the oven and leave undisturbed for 12 hours. Be sure to leave the oven on the whole time. I do this overnight.
4. Remove the dish from the oven and set to cool. Then cover and refrigerate.
5. The next morning scoop the thickened cream into a jar or jars, and cover and put back in the refrigerator. You can use the leftover cream for baking..
6. Spread the clotted cream on freshly baked scones.

## Grid

```yaml
setup:
  - Set oven to 180°F
notes:
  - The 12 hr bake works well overnight.
  - Use the leftover cream for baking.
  - Spread the clotted cream on freshly baked scones.
parts:
  - ingredients:
      - cream: 2 pints heavy cream (not ultrapasteurized)
    steps:
      - id: pour
        do: Pour into a heavy casserole dish, 1–3 inches deep
        with: [cream]
      - id: bake
        do: Bake uncovered and undisturbed 12 hr (leave the oven on)
        with: [pour]
      - id: chill
        do: Remove; cool; cover and refrigerate overnight
        with: [bake]
      - do: Scoop the thickened cream into jars; cover and refrigerate
        with: [chill]
```

---

Tags: vegetarian, oven, sweet, cold, make-ahead
