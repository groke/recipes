# Cinnabon (Copycat)

![Cinnabon (Copycat)](<Cinnabon (Copycat).jpg>)

**Serves:** 12 · **Prep:** 20 min · **Cook:** 2 hr 40 min · **Total:** 3 hr

**Source:** <http://allrecipes.com/recipe/20156/clone-of-a-cinnabon/>

## Ingredients

### Dough

- 1 cup warm milk 110 degrees F
- 2 eggs room temperature
- 1/3 cup margarine melted
- 4 1/2 cups bread flour
- 1 tsp salt
- 1/2 cup white sugar
- 1 package dry yeast

### Glaze

- 1 cup brown sugar packed
- 2 1/2 table ground cinnamon
- 1/3 cup butter softened

### Frosting

- 1 (3 ounce) package cream cheese softened
- 1/4 cup butter softened
- 1 1/2 cups confectioners' sugar
- 1/2 teaspoon vanilla extract
- 1/8 teaspoon salt

## Directions

1. For the dough, dissolve the yeast in the warm milk in a large bowl.
2. Add other ingredients and mix well.
3. Knead the dough into a large ball, using your hands dusted lightly with flour.
4. Put in a bowl, cover and let rise in a warm place about 1 hour or until the dough has doubled in size.
5. Turn it out onto a lightly floured surface, cover and let rest for 10 minutes.
6. In a small bowl, combine brown sugar and cinnamon.
7. Roll dough into a 16x21-inch rectangle. Spread dough with softened butter and sprinkle evenly with sugar/cinnamon mixture. Roll up dough and cut into 12 rolls. Place rolls in a lightly greased 9x13 inch baking pan. Cover and let rise until nearly doubled, about 30 minutes. Meanwhile, preheat oven to 400 degrees F (200 degrees C).
8. Bake rolls in preheated oven until golden brown, about 15 minutes. While rolls are baking, beat together frosting ingredients. Spread frosting on warm rolls before serving.

## Grid

```yaml
setup:
  - Lightly grease a 9x13 inch baking pan
  - Preheat oven to 400°F while the rolls rise
parts:
  - title: Dough
    id: dough
    ingredients:
      - yeast: 1 package dry yeast
      - milk: 1 cup warm milk (110°F)
      - eggs: 2 eggs, room temperature
      - margarine: 1/3 cup margarine, melted
      - flour: 4 1/2 cups bread flour
      - salt: 1 tsp salt
      - sugar: 1/2 cup white sugar
    steps:
      - id: dissolve
        do: Dissolve in a large bowl
        with: [yeast, milk]
      - id: mix
        do: Add and mix well
        with: [dissolve, eggs, margarine, flour, salt, sugar]
      - id: knead
        do: Knead into a large ball with lightly floured hands
        with: [mix]
      - id: rise
        do: Cover; let rise in a warm place about 1 hr until doubled
        with: [knead]
      - do: Turn out onto a floured surface; cover, rest 10 min
        with: [rise]
  - title: Glaze
    id: glaze
    ingredients:
      - brown_sugar: 1 cup brown sugar, packed
      - cinnamon: 2 1/2 Tbsp ground cinnamon
    steps:
      - do: Combine in a small bowl
        with: [brown_sugar, cinnamon]
  - title: Frosting
    id: frosting
    ingredients:
      - cream_cheese: 1 (3 oz) package cream cheese, softened
      - butter: 1/4 cup butter, softened
      - powdered: 1 1/2 cups confectioners' sugar
      - vanilla: 1/2 tsp vanilla extract
      - salt: 1/8 tsp salt
    steps:
      - do: Beat together
        with: [cream_cheese, butter, powdered, vanilla, salt]
  - title: Rolls
    ingredients:
      - butter: 1/3 cup butter, softened
    steps:
      - id: roll
        do: Roll into a 16x21 inch rectangle
        with: [dough]
      - id: fill
        do: Spread with butter; sprinkle evenly with sugar mixture
        with: [roll, butter, glaze]
      - id: shape
        do: Roll up; cut into 12 rolls; place in the pan; cover, rise about 30 min until nearly doubled
        with: [fill]
      - id: bake
        do: Bake 400°F about 15 min until golden brown
        with: [shape]
      - do: Spread on the warm rolls
        with: [bake, frosting]
```

---

Subcategory: Baked Goods
Tags: vegetarian, oven, sweet, warm
