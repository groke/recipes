# English Scones

![English Scones](<English Scones.jpg>)

**Serves:** 10 · **Prep:** 20 min · **Cook:** 40 min · **Total:** 1 hr

## Ingredients

- 2 cups all purpose flour
- 1/3 cup unsalted butter cold, cut into pieces
- 1/4 cup sugar
- 1 large egg
- 2 tsp baking powder
- 1 tsp pure vanilla extract
- 1/4 tsp salt
- 1/2 cup milk or half-and-half or heavy cream

## Directions

1. Preheat oven to 375 degrees and place the rack in the middle of the oven. Line a baking sheet with parchment paper.
2. In a large bowl, whisk or sift together the flour, sugar, baking powder and salt.
3. Cut the butter into small pieces and blend into the flour mixture with a pastry blender. The mixture should look like course crumbs.
4. In a small measuring cup whisk together the milk or cream, beaten egg and vanilla. Add this mixture to the flour mixture. Stir just until combined. Do not over mix.
5. Transfer to a lightly floured surface and knead the dough gently four or five times and then pat into a 7 inch round. Then using a lightly floured 2 ½ inch round cookie cutter, cut the dough into rounds.
6. Place the rounds on the prepared cookie sheet, spacing two inches apart. Brush the tops of the scones with a little cream. This helps to brown the tops of the scones during baking.
7. Bake for 15 to 18 minutes or until nicely browned and a toothpick inserted into the center of a scone comes out clean. Remove from the oven and transfer to a wire rack to cool.
8. Serve with Devon Cream, softly whipped cream, or clotted cream, and jam or curd. These scones are best the day they are made but can be covered and stored for a few days. They also freeze very well.
9. Makes about 10 2 ½ inch round scones.

## Grid

```yaml
setup:
  - Preheat oven to 375°F, rack in the middle
  - Line a baking sheet with parchment
notes:
  - Serve with Devon cream, softly whipped cream, or clotted cream, and jam or curd.
  - Best the day they are made, but they keep covered for a few days and freeze very well.
  - Makes about 10 scones.
parts:
  - ingredients:
      - flour: 2 cups all-purpose flour
      - sugar: 1/4 cup sugar
      - baking_powder: 2 tsp baking powder
      - salt: 1/4 tsp salt
      - butter: 1/3 cup cold unsalted butter, in small pieces
      - milk: 1/2 cup milk, half-and-half, or heavy cream
      - egg: 1 large egg, beaten
      - vanilla: 1 tsp pure vanilla extract
      - cream: A little cream for brushing
    steps:
      - id: dry
        do: Whisk or sift together in a large bowl
        with: [flour, sugar, baking_powder, salt]
      - id: crumbs
        do: Cut in with a pastry blender until like coarse crumbs
        with: [dry, butter]
      - id: wet
        do: Whisk together
        with: [milk, egg, vanilla]
      - id: dough
        do: Stir just until combined; don't overmix
        with: [crumbs, wet]
      - id: shape
        do: Knead gently 4–5 times on a floured surface; pat into a 7-inch round; cut 2 1/2-inch rounds; place 2 inches apart on the sheet
        with: [dough]
      - do: Brush tops; bake 15–18 min until browned and a toothpick comes out clean; cool on a rack
        with: [shape, cream]
```

---

Subcategory: Quick Bread
Tags: vegetarian, oven, sweet, warm, make-ahead
