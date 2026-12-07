# Breakfast Fried Rice (customized)

![Breakfast Fried Rice (customized)](<Breakfast Fried Rice (customized).jpg>)

**Cuisine:** Asian · **Serves:** 8 · **Prep:** 10 min · **Cook:** 40 min · **Total:** 50 min

**Source:** <http://allrecipes.com/recipe/240520/breakfast-fried-rice/>

## Ingredients

- 7 cups water
- 5 cups uncooked white rice
- 12+ slices bacon
- 1 lb Jimmy Dean breakfast sausage
- 1 cup bell peppers (any color) diced
- 10 eggs beaten
- 1 large yellow onion diced
- 1 cup frozen peas
- 1/2 cup coconut aminos or soy sauce
- 1/4 cup olive oil
- 1/2 tsp sesame oil

## Directions

1. Bring water and rice to a boil in a saucepan. Reduce heat to medium-low, cover, and simmer until rice is tender and liquid is absorbed, 20 to 25 minutes. OR use a rice cooker or an Instant Pot to cook the rice.
2. Bake bacon (separate recipe) OR place bacon in a large skillet and cook over medium-high heat, turning occasionally, until evenly browned, about 10 minutes. Transfer bacon slices to a paper-towel lined plate to drain and crumble into bite-size pieces; reserve rendered bacon fat in skillet.
3. Place frozen peas in your biggest mixing bowl. Add the crumbled bacon. Cook yellow onion and bell peppers, stirring often, until the onion is translucent. Add to the peas. Cook the breakfast sausage until no longer pink, set aside with the peas, onions, and peppers. Cook scrambled eggs in the same skillet over medium heat until slightly set, 1 to 3 minutes. Add to the mixing bowl. Add the cooked rice.
4. In a liquid measuring cup, stir together coconut aminos, olive oil, and sesame oil. Pour mixture over the rice. Fold everything in the mixing bowl together until all ingredients are evenly distributed.
5. Optional ingredients:
6. scallions, sliced
7. fresh cilantro
8. grape or cherry tomatoes
9. sriracha mayo
10. crushed red pepper flakes
11. sauteed zucchini or yellow squash

## Grid

```yaml
notes:
  - You can cook the rice in a rice cooker or Instant Pot instead.
  - You can bake the bacon instead (separate recipe).
  - "Optional add-ins: sliced scallions, fresh cilantro, grape or cherry tomatoes, sriracha mayo, crushed red pepper flakes, sautéed zucchini or yellow squash."
parts:
  - title: Fried rice
    ingredients:
      - water: 7 cups water
      - rice: 5 cups uncooked white rice
      - bacon: 12+ slices bacon
      - onion: 1 large yellow onion, diced
      - peppers: 1 cup bell peppers, diced
      - sausage: 1 lb Jimmy Dean breakfast sausage
      - eggs: 10 eggs, beaten
      - peas: 1 cup frozen peas
    steps:
      - id: cook_rice
        do: Boil; cover and simmer on medium-low until tender and water is absorbed, 20–25 min
        with: [water, rice]
      - id: cook_bacon
        do: Cook in a large skillet, medium-high, turning, until browned, about 10 min; drain and crumble; keep the fat in the skillet
        with: [bacon]
      - id: veg
        do: Cook in the bacon fat, stirring often, until onion is translucent
        with: [onion, peppers]
      - id: cook_sausage
        do: Cook until no longer pink
        with: [sausage]
      - id: scramble
        do: Scramble in the same skillet, medium heat, until slightly set, 1–3 min
        with: [eggs]
      - id: bowl
        do: Combine in your biggest mixing bowl
        with: [peas, cook_bacon, veg, cook_sausage, scramble, cook_rice]
      - do: Pour sauce over; fold until evenly mixed
        with: [bowl, sauce]
  - title: Sauce
    id: sauce
    ingredients:
      - aminos: 1/2 cup coconut aminos or soy sauce
      - olive: 1/4 cup olive oil
      - sesame: 1/2 tsp sesame oil
    steps:
      - do: Stir together in a liquid measuring cup
        with: [aminos, olive, sesame]
```

---

Subcategory: Egg Dishes
Tags: pork, stovetop, savory, warm
