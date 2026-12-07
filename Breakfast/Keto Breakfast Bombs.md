# Keto Breakfast Bombs

almost like a muffin

**Cuisine:** Keto · **Serves:** 10 · **Prep:** 20 min · **Cook:** 20 min · **Total:** 40 min

## Ingredients

- 2 cups finely ground almond flour
- 2 tsp baking powder
- 1/4 tsp baking soda
- 4 Tbsp cold butter cubed
- 1/3 cup sour cream
- 1 large egg
- 1/2 tsp apple cider vinegar
- 1/4 tsp salt
- 6 oz breakfast sausage cooked and crumbled
- 6 large eggs scrambled
- 4 slices bacon chopped roughly
- 1/2 cup shredded cheddar

## Directions

1. Place almond flour, baking powder and baking soda in a food processor or blender and pulse a few times to combine.
2. Add in the butter and pulse a few more times until large crumbles form.
3. Continue processing on low after adding in the sour cream, egg and apple cider vinegar. Add salt.
4. Turn off machine and allow mixture to rest for 5 minutes.
5. In a large bowl, toss the sausage, bacon, eggs, bacon, and cheese. Fold almond flour mixture into meat mixture.
6. Grease ten muffin tin cups. Fill muffin tins half way with batter.
7. Bake at 350 degrees for 12 minutes or until the edges turn golden brown. Let cool for 15 minutes before serving.
8. Store in an airtight container in the fridge for up to 5 days. Reheat in microwave for 20 seconds.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Grease 10 muffin cups
notes:
  - Store in an airtight container in the fridge up to 5 days. Reheat in the microwave for 20 seconds.
parts:
  - ingredients:
      - almond_flour: 2 cups finely ground almond flour
      - powder: 2 tsp baking powder
      - soda: 1/4 tsp baking soda
      - butter: 4 Tbsp cold butter, cubed
      - sour_cream: 1/3 cup sour cream
      - egg: 1 large egg
      - vinegar: 1/2 tsp apple cider vinegar
      - salt: 1/4 tsp salt
      - sausage: 6 oz breakfast sausage, cooked and crumbled
      - bacon: 4 slices bacon, roughly chopped
      - scrambled: 6 large eggs, scrambled
      - cheddar: 1/2 cup shredded cheddar
    steps:
      - id: pulse
        do: Pulse in a food processor to combine
        with: [almond_flour, powder, soda]
      - id: crumbs
        do: Pulse until large crumbles form
        with: [pulse, butter]
      - id: batter
        do: Process on low; rest 5 min
        with: [crumbs, sour_cream, egg, vinegar, salt]
      - id: meat
        do: Toss in a large bowl
        with: [sausage, bacon, scrambled, cheddar]
      - id: fold
        do: Fold batter into meat mixture
        with: [batter, meat]
      - do: Fill cups halfway; bake 350°F 12 min until edges are golden; cool 15 min
        with: [fold]
```

---

Subcategory: Baked Goods
Tags: pork, oven, savory, warm, keto, make-ahead
