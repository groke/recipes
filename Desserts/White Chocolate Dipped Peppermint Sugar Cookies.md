# White Chocolate Dipped Peppermint Sugar Cookies

![White Chocolate Dipped Peppermint Sugar Cookies](<White Chocolate Dipped Peppermint Sugar Cookies.jpg>)

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 1 hr

**Source:** <https://www.cookingclassy.com/white-chocolate-dipped-peppermint-sugar-cookies/>

## Ingredients

- 2 3/4 cups all-purpose flour
- 1 tsp baking soda
- 1/2 tsp salt
- 1/2 tsp cream of tartar
- 1 1/2 cups (320g) granulated sugar
- 1 cup (8 oz) unsalted butter softened
- 1 large egg
- 1 large egg yolk
- 1 tsp vanilla extract
- 3/4 tsp peppermint extract
- 2 1/2 cups (15 oz) white chocolate chips
- 2 1/2 tbsp (30g) shortening
- 1/3 cup (60g) peppermint bits or finely crushed candy can

## Directions

1. For the cookies: Preheat oven to 350 degrees. In a mixing bowl whisk together flour, baking soda, salt and cream of tartar for 20 seconds, set aside. In the bowl of an electric stand mixer fitted with the paddle attachment, cream together sugar and butter until combined. Mix in egg then mix in egg yolk, vanilla and peppermint extract. With mixer set on low speed slowly add in dry ingredients and mix just until combined (dough with will thick, so stop mixer and mix by hand to get flour at bottom if needed). Scoop dough out 1 1/2 Tbsp (about 33g) at a time and shape into balls. Transfer to a baking sheet lined with parchment paper or a silicone liner, spacing cookies 2-inches apart (chill dough balls that aren't currently baking in refrigerator on plates). Bake in preheated oven 10 - 11 minutes (cookies should appear slightly under-baked). Remove from oven and allow to rest several minutes then transfer to a wire rack to cool completely. For the coating: Place chocolate chips and shortening in a medium microwave safe bowl and heat in microwave on 50% power in 20 second intervals, stirring well between intervals until melted and smooth. Dip half of cooled cookies in white chocolate allowing excess to run off (or slide bottom slightly along edge of bowl) then transfer to wax paper and immediately sprinkle with peppermint bits. Allow to set at room temperature or in refrigerator. Store in an airtight container at room temperature. Recipe source: Cooking Classy

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Line a baking sheet with parchment or a silicone liner
notes:
  - The dough is thick; stop the mixer and mix by hand if flour stays at the bottom.
  - Chill the dough balls that aren't baking yet on plates in the fridge.
  - Store in an airtight container at room temperature.
parts:
  - title: Cookies
    id: cookies
    ingredients:
      - flour: 2 3/4 cups all-purpose flour
      - soda: 1 tsp baking soda
      - salt: 1/2 tsp salt
      - tartar: 1/2 tsp cream of tartar
      - sugar: 1 1/2 cups (320g) granulated sugar
      - butter: 1 cup (8 oz) unsalted butter, softened
      - egg: 1 large egg
      - yolk: 1 large egg yolk
      - vanilla: 1 tsp vanilla extract
      - peppermint: 3/4 tsp peppermint extract
    steps:
      - id: dry
        do: Whisk 20 sec
        with: [flour, soda, salt, tartar]
      - id: cream
        do: Cream with the paddle until combined
        with: [sugar, butter]
      - id: wet
        do: Mix in the egg, then the yolk and extracts
        with: [cream, egg, yolk, vanilla, peppermint]
      - id: dough
        do: On low, slowly add the dry mix; mix just until combined
        with: [wet, dry]
      - do: Shape 1 1/2 Tbsp balls, 2 in apart; bake 10–11 min (slightly underbaked); rest a few min, then cool on a rack
        with: [dough]
  - title: Coating
    ingredients:
      - chips: 2 1/2 cups (15 oz) white chocolate chips
      - shortening: 2 1/2 Tbsp (30g) shortening
      - bits: 1/3 cup (60g) peppermint bits or finely crushed candy cane
    steps:
      - id: melt
        do: Microwave at 50% power in 20-sec bursts, stirring, until smooth
        with: [chips, shortening]
      - id: dip
        do: Dip half of each cooled cookie; let the excess run off; set on wax paper
        with: [cookies, melt]
      - do: Sprinkle on at once; let set at room temperature or in the fridge
        with: [dip, bits]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, sweet
