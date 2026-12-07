# Slow Cooker Cheesy Bacon Ranch Potatoes (customized)

![Slow Cooker Cheesy Bacon Ranch Potatoes (customized)](<Slow Cooker Cheesy Bacon Ranch Potatoes (customized).jpg>)

**Serves:** 8 · **Prep:** 30 min · **Cook:** 15 min · **Total:** 45 min

**Source:** <https://damndelicious.net/2014/09/27/slow-cooker-cheesy-bacon-ranch-potatoes/> (saved from Pinterest: <https://www.pinterest.com/pin/194147433912816172/>)

## Ingredients

- 6 slices bacon
- 3 pounds red potatoes, chopped
- 1 1/2 cups shredded cheddar cheese, divided
- 1 tbsp Ranch Seasoning and Salad Dressing Mix (or more, to taste)
- 2 tbsp chopped chives

## Directions

1. Heat oven to 400°F. Bake bacon on a foil-lined sheet until crisp, 12-14 minutes. Cool and crumble.
2. Line the slow cooker with foil, leaving enough overhang to cover the top, and spray with nonstick spray.
3. Layer potatoes, cheese, ranch seasoning and bacon; repeat twice more, holding back 1/2 cup cheese.
4. Fold the foil over the potatoes, cover, and cook on low 7-8 hours or high 3-4 hours, until tender.
5. Sprinkle the reserved cheese on top; cover until melted, 1-2 minutes.
6. Serve garnished with chives.

## Grid

```yaml
setup:
  - Heat oven to 400°F
  - Line the slow cooker with foil, leaving enough overhang to cover the top; spray with nonstick spray
parts:
  - ingredients:
      - bacon: 6 slices bacon
      - potatoes: 3 lbs red potatoes, chopped
      - cheese: 1 cup shredded cheddar cheese
      - ranch: 1 Tbsp Ranch seasoning mix (or more, to taste)
      - cheese_top: 1/2 cup shredded cheddar cheese
      - chives: 2 Tbsp chopped chives
    steps:
      - id: crisp
        do: Bake on a foil-lined sheet until crisp, 12–14 min; cool and crumble
        with: [bacon]
      - id: layer
        do: Layer in the slow cooker in three rounds
        with: [potatoes, cheese, ranch, crisp]
      - id: cook
        do: Fold foil over; cover; cook on low 7–8 hr or high 3–4 hr until tender
        with: [layer]
      - id: melt
        do: Sprinkle on; cover until melted, 1–2 min
        with: [cook, cheese_top]
      - do: Garnish and serve
        with: [melt, chives]
```

---

Subcategory: Potatoes
Tags: pork, slow-cooker, oven, savory, warm
