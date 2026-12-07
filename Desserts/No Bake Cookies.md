# No Bake Cookies

![No Bake Cookies](<No Bake Cookies.jpg>)

**Cuisine:** American · **Serves:** 12 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 2 cup Sugar
- 1/2 cup milk
- 1/3 cup Cocoa powder
- 1/2 cup Butter
- 1/2 cup creamy Peanut butter
- 3 cup Quick Oats

## Directions

1. Combine sugar, milk, cocoa and butter in saucepan over medium heat; bring to a boil. Continue to boil for 1 1/2 minutes; remove from heat. Stir in peanut butter until melted. Add oats.
2. Drop by spoonfuls on wax paper and let cool.

## Grid

```yaml
parts:
  - ingredients:
      - sugar: 2 cups sugar
      - milk: 1/2 cup milk
      - cocoa: 1/3 cup cocoa powder
      - butter: 1/2 cup butter
      - peanut_butter: 1/2 cup creamy peanut butter
      - oats: 3 cups quick oats
    steps:
      - id: boil
        do: Bring to a boil in a saucepan over medium heat; boil 1 1/2 min; remove from heat
        with: [sugar, milk, cocoa, butter]
      - id: pb
        do: Stir in until melted
        with: [boil, peanut_butter]
      - id: add_oats
        do: Add
        with: [pb, oats]
      - do: Drop by spoonfuls on wax paper; let cool
        with: [add_oats]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, stovetop, quick, sweet
