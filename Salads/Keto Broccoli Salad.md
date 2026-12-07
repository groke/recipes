# Keto Broccoli Salad

**Cuisine:** American · **Serves:** 4 · **Prep:** 25 min · **Cook:** 15 min · **Total:** 40 min

## Ingredients

- Salad:
- kosher salt
- 8 cups broccoli florets
- 1/2 cup shredded Cheddar
- 1/4 cup red onion thinly sliced
- 6 slices bacon cooked and crumbled
- 2 Tbsp freshly chopped chives
- Dressing:
- 1 and 1/3 cup mayonnaise
- 4 Tbsp apple cider vinegar
- 2 Tbsp dijon mustard
- a pinch kosher salt
- a pinch black pepper

## Directions

1. In a medium pot or saucepan, bring 6 cups of salted water to a boil. While waiting for the water to boil, prepare a large bowl with ice water.
2. Add broccoli florets to the boiling water and cook until tender, 1 to 2 minutes. Remove florets with a slotted spoon and place in the ice water. When cool, drain florets in a colander.
3. In a medium bowl, whisk to combine dressing ingredients. Season to taste with salt and pepper.
4. Combine all salad ingredients in a large bowl and pour dressing on top. Toss until all ingredients are combined and fully coated in dressing. Refrigerate until ready to serve.

## Grid

```yaml
parts:
  - title: Salad
    ingredients:
      - water: 6 cups water
      - salt: Kosher salt
      - broccoli: 8 cups broccoli florets
      - ice_water: Large bowl of ice water
      - cheddar: 1/2 cup shredded Cheddar
      - onion: 1/4 cup red onion, thinly sliced
      - bacon: 6 slices bacon, cooked and crumbled
      - chives: 2 Tbsp freshly chopped chives
    steps:
      - id: blanch
        do: Bring salted water to a boil; cook broccoli until tender, 1–2 min
        with: [water, salt, broccoli]
      - id: chill
        do: Move broccoli to ice water with a slotted spoon; when cool, drain
        with: [blanch, ice_water]
      - id: toss
        do: Combine in a large bowl; pour dressing over; toss until fully coated
        with: [chill, cheddar, onion, bacon, chives, dressing]
      - do: Refrigerate until ready to serve
        with: [toss]
  - title: Dressing
    id: dressing
    ingredients:
      - mayo: 1 1/3 cups mayonnaise
      - vinegar: 4 Tbsp apple cider vinegar
      - mustard: 2 Tbsp Dijon mustard
      - d_salt: Pinch kosher salt
      - pepper: Pinch black pepper
    steps:
      - do: Whisk together in a medium bowl; season to taste
        with: [mayo, vinegar, mustard, d_salt, pepper]
```

---

Subcategory: Vegetable Salads
Tags: pork, stovetop, quick, savory, cold, keto
