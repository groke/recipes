# Peanut Butter Cookies

From Grace Walker Maupin

**Serves:** 3 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 cup shortening
- 2 eggs
- 1 cup brown sugar
- 1 tsp baking powder
- 1 cup peanut butter
- 1 1/2 tsp baking soda
- 2 1/2 cups flour
- 1/2 tsp salt

## Directions

1. Roll into balls and place three inches apart. Dip fork in flour and press each ball to flatten.
2. Bake at 375 for 10 to 12 minutes. To speed the process, measure cookies and set aside on waxed paper or plate. This gives you cookies ready to place on cookie sheet when the next pan comes out of the oven.

## Grid

```yaml
setup:
  - Preheat oven to 375°F
notes:
  - The recipe gives no mixing directions; combine the dough as for any drop cookie.
  - To speed things up, shape all the cookies ahead onto waxed paper or a plate, ready for the next pan.
parts:
  - ingredients:
      - shortening: 1 cup shortening
      - brown_sugar: 1 cup brown sugar
      - peanut_butter: 1 cup peanut butter
      - eggs: 2 eggs
      - flour: 2 1/2 cups flour
      - baking_powder: 1 tsp baking powder
      - soda: 1 1/2 tsp baking soda
      - salt: 1/2 tsp salt
      - fork_flour: Flour for the fork
    steps:
      - id: dough
        do: Mix into a dough
        with: [shortening, brown_sugar, peanut_butter, eggs, flour, baking_powder, soda, salt]
      - id: shape
        do: Roll into balls 3 inches apart; flatten with a floured fork
        with: [dough, fork_flour]
      - do: Bake 10–12 min
        with: [shape]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, quick, sweet
