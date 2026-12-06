# Monster Cookies

![Monster Cookies](<Monster Cookies.jpg>)

From the Haugens - Given to Kevin & Meg as part of a wedding gift

**Serves:** 40 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 cup Margarine
- 3 cup Creamy Peanut Butter
- 2 1/4 cup Brown sugar
- 2 cup Granulated sugar
- 1/2 Tbsp Light Corn Syrup
- 1/2 Tbsp Vanilla extract
- 4 teaspoon Baking Soda
- 6 oz Chocolate Chips

## Directions

1. Cream together margarine, peanut butter and sugars.
2. Add Corn syrup, vanilla, baking soda and eggs.
3. Mix until well blended
4. Stir in chips, candies and oats.
5. Use 1/4 cup of dough for each cookie. Flatten on ungreased cookie sheet - about 6 per pan. Bake at 350 degrees for 15 minutes.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
parts:
  - ingredients:
      - margarine: 1 cup margarine
      - peanut_butter: 3 cups creamy peanut butter
      - brown_sugar: 2 1/4 cups brown sugar
      - sugar: 2 cups granulated sugar
      - corn_syrup: 1/2 Tbsp light corn syrup
      - vanilla: 1/2 Tbsp vanilla extract
      - soda: 4 tsp baking soda
      - eggs: Eggs
      - chips: 6 oz chocolate chips
      - candies: Candies
      - oats: Oats
    steps:
      - id: cream
        do: Cream together
        with: [margarine, peanut_butter, brown_sugar, sugar]
      - id: wet
        do: Add; mix until well blended
        with: [cream, corn_syrup, vanilla, soda, eggs]
      - id: stir
        do: Stir in
        with: [wet, chips, candies, oats]
      - do: Flatten 1/4 cup dough per cookie on an ungreased sheet, about 6 per pan; bake 15 min
        with: [stir]
```

---

Subcategory: Cookies and Bars
