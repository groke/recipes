# Navajo tacos

![Navajo tacos](<Navajo tacos.jpg>)

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 Tbsp olive oil
- 1 lb lean ground beef
- 1/2 cup yellow onion diced
- 2 cloves garlic finely minced
- 2 tsp chili powder
- 1 tsp paprika
- 1/2 tsp cumin
- 1 (15 oz) can dark red kidney beans drained and rinsed
- 1 (14.5 oz) can petite diced tomatoes drained
- 1 (4 oz) can diced green chilis
- salt and pepper
- Navajo Fry Bread
- Yields 8 (6 inch) fry breads
- Ingredients:
- 2 cups all-purpose flour
- 1 1/2 tsp baking powder
- 1/2 tsp active dry yeast
- 1/2 tsp salt
- 3/4 - 1 cup warm milk (110 degrees)
- 1 Tbsp butter or shortening melted
- Vegetable oil for frying (sometimes I use half olive oil)

## Directions

1. Heat olive oil in a large non-stick skillet over medium high heat. Once oil is hot, crumble beef into oil, add onions and cook, stirring occasionally and breaking up beef when stirring, until beef has browned and cooked through. Drain fat from beef and return to skillet (my mom doesn't drain the fat, she says it gives it more flavor so you can leave it if you'd like). Stir in garlic, chili powder, paprika, cumin, kidney beans, canned diced tomatoes and green chilis then season mixture with salt and pepper to taste. Simmer, uncovered for 10-15 minutes. Using a slotted spoon, spoon mixture over Navajo Fry bread, then top with lettuce, cheese, tomatoes and sour cream (and any of the other optional toppings listed). Serve immediately.
2. Directions:
3. In a mixing bowl, whisk together flour, baking powder, yeast and salt. Whisk melted butter into warm milk and pour milk mixture into dry ingredients. Stir until mixture comes together and forms a ball, dough should be slightly sticky and elastic so add an up to an additional 1/4 cup milk as needed. Cover dough with plastic wrap and allow to rest 10 minutes. Heat 1 inch of oil in a large cast iron skillet to 350 - 360 degrees over stove top. Divide rested dough into 12 equal pieces. Working with floured hands and one piece of dough at a time, roll dough out on a lightly floured surface into a 6 inch circle and gently drop into hot oil, and cook until golden brown 1-2 minutes per side (second side will cook faster). Remove from oil and drain onto a plate or baking sheet lined with paper towels. Serve warm with Navajo Taco topping or for dessert, spread with honey butter.

## Grid

```yaml
notes:
  - You can leave the beef fat in for more flavor.
  - The ingredient list says the dough makes 8 (6-inch) fry breads, but the directions divide it into 12.
  - For dessert, spread warm fry bread with honey butter.
parts:
  - title: Taco Meat
    id: meat
    ingredients:
      - olive_oil: 1 Tbsp olive oil
      - beef: 1 lb lean ground beef
      - onion: 1/2 cup yellow onion, diced
      - garlic: 2 cloves garlic, finely minced
      - chili: 2 tsp chili powder
      - paprika: 1 tsp paprika
      - cumin: 1/2 tsp cumin
      - beans: 1 (15 oz) can dark red kidney beans, drained and rinsed
      - tomatoes: 1 (14.5 oz) can petite diced tomatoes, drained
      - green_chilis: 1 (4 oz) can diced green chilis
      - salt_pepper: Salt and pepper
    steps:
      - id: heat
        do: Heat in a large non-stick skillet, medium-high
        with: [olive_oil]
      - id: brown
        do: Crumble in beef, add onions; cook until browned; drain fat
        with: [heat, beef, onion]
      - id: stir
        do: Stir in; season to taste
        with: [brown, garlic, chili, paprika, cumin, beans, tomatoes, green_chilis, salt_pepper]
      - do: Simmer uncovered 10–15 min
        with: [stir]
  - title: Navajo Fry Bread
    id: fry_bread
    ingredients:
      - flour: 2 cups all-purpose flour
      - baking_powder: 1 1/2 tsp baking powder
      - yeast: 1/2 tsp active dry yeast
      - salt: 1/2 tsp salt
      - milk: 3/4–1 cup warm milk (110°F)
      - butter: 1 Tbsp butter or shortening, melted
      - fry_oil: Vegetable oil for frying (or half olive oil)
    steps:
      - id: dry
        do: Whisk together
        with: [flour, baking_powder, yeast, salt]
      - id: wet
        do: Whisk together
        with: [milk, butter]
      - id: dough
        do: Stir into a slightly sticky ball (add up to 1/4 cup more milk); cover, rest 10 min
        with: [dry, wet]
      - id: heat_oil
        do: Heat 1 inch in a large cast iron skillet to 350–360°F
        with: [fry_oil]
      - do: Divide into 12; roll each to a 6-inch circle on a floured surface; fry 1–2 min per side until golden; drain on paper towels
        with: [dough, heat_oil]
  - title: Navajo Tacos
    ingredients:
      - lettuce: Lettuce
      - cheese: Cheese
      - diced_tomatoes: Tomatoes
      - sour_cream: Sour cream
    steps:
      - do: Spoon meat over warm fry bread with a slotted spoon; top; serve immediately
        with: [fry_bread, meat, lettuce, cheese, diced_tomatoes, sour_cream]
```

---

Subcategory: Tacos, Burritos and Enchiladas
Tags: beef, stovetop, fried, savory, warm
