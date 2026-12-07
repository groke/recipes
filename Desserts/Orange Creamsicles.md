# Orange Creamsicles

![Orange Creamsicles](<Orange Creamsicles.jpg>)

**Serves:** 6 · **Prep:** 30 min · **Cook:** 1 hr · **Total:** 1 hr 30 min

**Source:** <http://www.ovenloveblog.com/orange-creamsicles/>

## Ingredients

- 1 cup orange juice (fresh or frozen) or concentrate for more orange flavor
- 1 cup heavy cream or full fat coconut milk or melted vanilla ice cream
- 3 tablespoons honey
- 1/4 teaspoon orange extract
- 1/2 teaspoon vanilla extract

## Directions

1. In a medium bowl, whisk all ingredients together.
2. Pour mixture into popsicle molds. Let set for 30-60 minutes, then add popsicle sticks. Freeze for another 4-6 hours or until frozen.
3. When you're ready to serve, run some warm water along your popsicle mold to loosen the popsicles and serve immediately.

## Grid

```yaml
parts:
  - ingredients:
      - oj: 1 cup orange juice (fresh or frozen) or concentrate
      - cream: 1 cup heavy cream, full-fat coconut milk, or melted vanilla ice cream
      - honey: 3 Tbsp honey
      - orange_extract: 1/4 tsp orange extract
      - vanilla: 1/2 tsp vanilla extract
    steps:
      - id: whisk
        do: Whisk together
        with: [oj, cream, honey, orange_extract, vanilla]
      - id: set
        do: Pour into popsicle molds; set 30–60 min; add sticks
        with: [whisk]
      - id: freeze
        do: Freeze 4–6 hr until frozen
        with: [set]
      - do: Run warm water over the mold to loosen; serve at once
        with: [freeze]
```

---

Subcategory: Frozen Treats
Tags: vegetarian, no-cook, sweet, cold, make-ahead
