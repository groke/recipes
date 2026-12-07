# Mini Club Tea Sandwiches (customized)

![Mini Club Tea Sandwiches (customized)](<Mini Club Tea Sandwiches (customized).jpg>)

mini sandwiches great for appetizers or parties

**Cuisine:** American · **Serves:** 10 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://www.foodnetwork.com/recipes/marcela-valladolid/mini-club-tea-sandwiches>

## Ingredients

- 5 slices Mild cheddar cheese
- 1 loaf sliced bread (about 20 slices)
- 3/4 cup mayonnaise
- Kosher salt and freshly ground black pepper
- 1 head Boston lettuce separated into leaves
- 10 slices cocktail tomatoes
- 1 1/2 pounds store-bought carved turkey
- 1 avocado thinly sliced
- 14 slices cooked bacon cut into halves
- Sea salt
- Extra-virgin olive oil for drizzling

## Directions

1. Trim the crust from the bread and cut the slices in half if desired. Toast the bread on both sides until lightly toasted.
2. Assemble the sandwiches:
3. Start by spreading the bread with the mayo;
4. layer with a lettuce leaf (torn to match the size of the bread),
5. 1 slice of cheese, 1 slice of tomato, a slice of turkey, a slice of avocado and two pieces of bacon.
6. Top with a second slice of bread and skewer with cocktails forks. Sprinkle with a pinch of sea salt and drizzle with olive oil.

## Grid

```yaml
parts:
  - ingredients:
      - bread: 1 loaf sliced bread (about 20 slices)
      - mayo: 3/4 cup mayonnaise
      - salt_pepper: Kosher salt and freshly ground black pepper
      - lettuce: 1 head Boston lettuce, separated into leaves
      - cheese: 5 slices mild cheddar cheese
      - tomato: 10 slices cocktail tomatoes
      - turkey: 1 1/2 lbs store-bought carved turkey
      - avocado: 1 avocado, thinly sliced
      - bacon: 14 slices cooked bacon, halved
      - sea_salt: Sea salt
      - oil: Extra-virgin olive oil for drizzling
    steps:
      - id: toast
        do: Trim crusts; halve slices if desired; toast lightly on both sides
        with: [bread]
      - id: spread
        do: Spread mayo on the bread; season
        with: [toast, mayo, salt_pepper]
      - id: layer
        do: Layer a lettuce leaf (torn to size), 1 slice each of cheese, tomato, turkey and avocado, and 2 pieces of bacon
        with: [spread, lettuce, cheese, tomato, turkey, avocado, bacon]
      - id: top
        do: Top with a second slice of bread; skewer with cocktail forks
        with: [layer]
      - do: Sprinkle with a pinch of sea salt; drizzle with olive oil
        with: [top, sea_salt, oil]
```

---

Subcategory: Wraps and Rolls
Tags: chicken, quick, savory, cold
