# English Muffins Breakfast Pizza

![English Muffins Breakfast Pizza](<English Muffins Breakfast Pizza.jpg>)

**Serves:** 1 · **Prep:** 5 min · **Cook:** 10 min · **Total:** 15 min

## Ingredients

- English muffins each half makes one mini pizza
- butter
- cooked ground breakfast sausage or bacon
- shredded cheddar cheese
- scrambled eggs

## Directions

1. Cut open each English muffin to make two pizza crusts per muffin. Place pizza crusts on cookie sheet, open side up. Bake at 350 for 4 or 5 minutes to lightly crisp crust. (breading may be somewhat mushy once pizza is complete if you skip this step). Remove from oven, dress with butter and desired toppings. Bake at 400 until cheese is melted, about 8 minutes. Serve whole or for children cut into quarters. One mini pizza equals serving size of one regular slice of pizza.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
notes:
  - Crisping the crusts first keeps the bread from getting mushy.
  - Serve whole, or cut into quarters for children.
  - One mini pizza equals one regular slice of pizza.
parts:
  - ingredients:
      - muffins: English muffins (each half makes one mini pizza)
      - butter: Butter
      - sausage: Cooked ground breakfast sausage or bacon
      - eggs: Scrambled eggs
      - cheese: Shredded cheddar cheese
    steps:
      - id: crisp
        do: Split open; place open side up on a cookie sheet; bake 350°F 4–5 min
        with: [muffins]
      - id: top
        do: Spread with butter; add toppings
        with: [crisp, butter, sausage, eggs, cheese]
      - do: Bake 400°F about 8 min, until the cheese melts
        with: [top]
```

---

Subcategory: Egg Dishes
Tags: pork, oven, quick, savory, warm
