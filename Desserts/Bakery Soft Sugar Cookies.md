# Bakery Soft Sugar Cookies

![Bakery Soft Sugar Cookies](<Bakery Soft Sugar Cookies.jpg>)

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 3 1/8 cups AP flour
- 1 cup sugar
- 1 tsp soda
- 1 egg beaten
- 1/2 tsp salt
- 1 tsp vanilla
- 1/2 cup butter
- 1/2 cup sour cream

## Directions

1. Combine flour, salt and soda; set aside. Beat together butter and sugar.
2. Add egg, vanilla and sour cream, mixing well. Combine with flour mixture.
3. Roll dough out to ½ inch thick, cut out desired shapes. If dough isn't firm enough refrigerate for 1 hour.
4. Bake at 375 for 8 to 10 minutes.

## Grid

```yaml
setup:
  - Preheat oven to 375°F
parts:
  - ingredients:
      - flour: 3 1/8 cups AP flour
      - salt: 1/2 tsp salt
      - soda: 1 tsp baking soda
      - butter: 1/2 cup butter
      - sugar: 1 cup sugar
      - egg: 1 egg, beaten
      - vanilla: 1 tsp vanilla
      - sour_cream: 1/2 cup sour cream
    steps:
      - id: dry
        do: Combine; set aside
        with: [flour, salt, soda]
      - id: cream
        do: Beat together
        with: [butter, sugar]
      - id: wet
        do: Add; mix well
        with: [cream, egg, vanilla, sour_cream]
      - id: dough
        do: Combine
        with: [dry, wet]
      - id: cut
        do: Roll 1/2 inch thick; cut shapes (chill 1 hr if dough is soft)
        with: [dough]
      - do: Bake 375°F 8–10 min
        with: [cut]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, quick, sweet
