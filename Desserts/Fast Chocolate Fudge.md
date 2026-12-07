# Fast Chocolate Fudge

**Cuisine:** American · **Serves:** 64 · **Prep:** 15 min · **Cook:** 30 min · **Total:** 15 min

## Ingredients

- 16 oz Semisweet chocolate chopped fine
- 2 oz Unsweetened chocolate chopped fine
- 1/2 tsp baking soda
- 1/8 tsp salt
- 14 oz can sweetended condensed milk
- 1 Tbsp Vanilla extract
- 1 cup chopped walnuts

## Directions

1. The quality of the chocolate used will affect the flavor and texture of the fudge. We prefer Ghirardelli semisweet and unsweetened chocolate in this recipe. Don't be tempted to make this fudge without the walnuts; they are crucial to the texture. If you prefer, you can use toasted nuts in this recipe. Make sure to remove the fudge from the double boiler before the chocolate is fully melted. If the chocolate stays in the double boiler too long, there is the possibility of the chocolate separating and producing a greasy fudge. This fudge will change texture and become drier the longer it is stored. Store the fudge, tightly wrapped in plastic, in a cool place for up to 2 weeks or in the freezer for 3 months. If frozen, allow ample time to let it reach room temperature before cutting.
2. Directions:
3. Cut 12-inch length extra-wide heavy-duty aluminum foil; fold edges back to form 7 1/2-inch width. With folded sides facing down, fit foil securely into bottom and up sides of 8-inch-square baking pan, allowing excess to overhang pan sides. Spray foil with nonstick cooking spray.
4. Toss chocolates, baking soda, and salt in medium heatproof bowl until baking soda is evenly distributed. Stir in sweetened condensed milk and vanilla. Set bowl over 4-quart saucepan containing 2 cups simmering water. Stir with rubber spatula until chocolate is almost fully melted and few small pieces remain, 2 to 4 minutes.
5. Remove bowl from heat and continue to stir until chocolate is fully melted and mixture is smooth, about 2 minutes. Stir in walnuts. Transfer fudge to prepared pan and spread in even layer with spatula. Refrigerate until set, about 2 hours. Remove fudge from pan using foil and cut into squares.
6. TO MAKE DOUBLE BATCH: Line 13 by 9-inch pan with two sheets of foil placed perpendicular to each other and double amounts of all ingredients. In step 2, use large heatproof bowl and Dutch oven containing 4 cups simmering water.

## Grid

```yaml
setup:
  - Fold a 12-inch length of extra-wide heavy foil to 7 1/2 inches wide; fit it, folds down, into an 8-inch square pan with the ends overhanging
  - Spray the foil with nonstick cooking spray
notes:
  - Chocolate quality affects flavor and texture; Ghirardelli semisweet and unsweetened are preferred.
  - Don't leave out the walnuts; they are crucial to the texture. Toasted nuts work too.
  - Take the bowl off the heat before the chocolate is fully melted, or it can separate and turn greasy.
  - The fudge gets drier the longer it is stored. Wrap tightly in plastic; keep in a cool place up to 2 weeks or freeze up to 3 months. Bring frozen fudge to room temperature before cutting.
  - "Double batch: line a 13x9 pan with two sheets of foil placed crosswise, double everything, and use a large bowl over a Dutch oven with 4 cups simmering water."
parts:
  - ingredients:
      - semisweet: 16 oz semisweet chocolate, chopped fine
      - unsweetened: 2 oz unsweetened chocolate, chopped fine
      - soda: 1/2 tsp baking soda
      - salt: 1/8 tsp salt
      - milk: 14 oz can sweetened condensed milk
      - vanilla: 1 Tbsp vanilla extract
      - walnuts: 1 cup chopped walnuts
    steps:
      - id: toss
        do: Toss in a medium heatproof bowl until the soda is evenly spread
        with: [semisweet, unsweetened, soda, salt]
      - id: stir
        do: Stir in
        with: [toss, milk, vanilla]
      - id: melt
        do: Set over a saucepan with 2 cups simmering water; stir until almost melted, 2–4 min
        with: [stir]
      - id: smooth
        do: Off heat, stir until smooth, about 2 min; stir in
        with: [melt, walnuts]
      - do: Spread in the pan; refrigerate until set, about 2 hours; lift out by the foil and cut into squares
        with: [smooth]
```

---

Subcategory: Chocolate
Tags: vegetarian, stovetop, sweet, cold, make-ahead
