# Z Blanch Cookies

Passed down from Grandma's Grace Walker Maupin and Ruby June Maupin Emerson. These cookies were originally baked in a wood-burning stove.

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1/2 tsp salt
- 4 eggs
- 1 tsp baking powder
- 1 tsp vanilla
- 1 cup sugar
- flour enough to roll out
- 1 cup butter

## Directions

1. These were originally baked in a wood fired oven. Not sure how they got the name Blanch but these are sugar cookies. Unfortunately they don't taste very good but it's a family recipe.
2. Bake at 350 until lightly browned.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
notes:
  - These were originally baked in a wood-fired oven.
  - Not sure how they got the name Blanch, but these are sugar cookies. They don't taste very good, but it's a family recipe.
parts:
  - ingredients:
      - butter: 1 cup butter
      - sugar: 1 cup sugar
      - eggs: 4 eggs
      - vanilla: 1 tsp vanilla
      - salt: 1/2 tsp salt
      - bp: 1 tsp baking powder
      - flour: Flour, enough to roll out
    steps:
      - id: dough
        do: Mix into a dough
        with: [butter, sugar, eggs, vanilla, salt, bp, flour]
      - id: roll
        do: Roll out and cut
        with: [dough]
      - do: Bake 350°F until lightly browned
        with: [roll]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, sweet
