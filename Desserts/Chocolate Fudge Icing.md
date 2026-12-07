# Chocolate Fudge Icing

![Chocolate Fudge Icing](<Chocolate Fudge Icing.jpg>)

**Serves:** 4 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 2/3 cup butter or margarine
- 1 1/3 cup cocoa
- 6 cups confectioners' sugar
- 2/3 cup milk
- 2 teaspoons vanilla extract

## Directions

1. Melt butter in saucepan over medium heat.
2. Add cocoa and heat just until mixture begins to boil, stirring constantly until smooth. Pour into mixer bowl.
3. Cool.
4. Alternate adding confectioners' sugar and milk, beating to spreading consistency.
5. Blend in vanilla.
6. Makes: 4 cups of icing.

## Grid

```yaml
notes:
  - Makes 4 cups of icing.
parts:
  - ingredients:
      - butter: 2/3 cup butter or margarine
      - cocoa: 1 1/3 cups cocoa
      - sugar: 6 cups confectioners' sugar
      - milk: 2/3 cup milk
      - vanilla: 2 tsp vanilla extract
    steps:
      - id: melt
        do: Melt in a saucepan over medium heat
        with: [butter]
      - id: boil
        do: Heat just until it begins to boil, stirring until smooth; pour into mixer bowl; cool
        with: [melt, cocoa]
      - id: beat
        do: Add alternately, beating to spreading consistency
        with: [boil, sugar, milk]
      - do: Blend in
        with: [beat, vanilla]
```

---

Subcategory: Dessert Sauces
Tags: vegetarian, stovetop, quick, sweet
