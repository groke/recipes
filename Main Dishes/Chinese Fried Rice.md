# Chinese Fried Rice

![Chinese Fried Rice](<Chinese Fried Rice.jpg>)

**Cuisine:** Chinese · **Serves:** 4 · **Prep:** 10 min · **Cook:** 20 min · **Total:** 30 min

**Source:** <http://www.food.com/recipe/chinese-fried-rice-38748>

## Ingredients

- 3/4 cup finely chopped onion
- 2 1/2 tablespoons oil
- 1 egg lightly beaten (or more eggs if you like)
- 3 drops soy sauce
- 3 drops sesame oil
- 8 ounces cooked pork or chicken chopped
- 1/2 cup carrot finely chopped, very small
- 1/2 cup frozen peas thawed
- 4 cups cold cooked rice grains separated (preferably medium grain)
- 4 green onions chopped
- 2 cups bean sprouts
- 2 tablespoons light soy sauce (add more if you like)

## Directions

1. Heat 1 tbsp oil in wok; add chopped onions and stir-fry until onions turn a nice brown color, about 8-10 minutes; remove from wok.
2. Allow wok to cool slightly.
3. Mix egg with 3 drops of soy and 3 drops of sesame oil; set aside.
4. Add 1/2 tbsp oil to wok, swirling to coat surfaces; add egg mixture; working quickly, swirl egg until egg sets against wok; when egg puffs, flip egg and cook other side briefly; remove from wok, and chop into small pieces.
5. Heat 1 tbsp oil in wok; add selected meat to wok, along with carrots, peas, and cooked onion; stir-fry for 2 minutes.
6. Add rice, green onions, and bean sprouts, tossing to mix well; stir-fry for 3 minutes.
7. Add 2 tbsp of light soy sauce and chopped egg to rice mixture and fold in; stir-fry for 1 minute more; serve.
8. Set out additional soy sauce on the table, if desired.

## Grid

```yaml
notes:
  - Set out extra soy sauce at the table, if you like.
parts:
  - ingredients:
      - oil_onion: 1 Tbsp oil
      - onion: 3/4 cup finely chopped onion
      - egg: 1 egg, lightly beaten (or more)
      - soy_drops: 3 drops soy sauce
      - sesame: 3 drops sesame oil
      - oil_egg: 1/2 Tbsp oil
      - oil_meat: 1 Tbsp oil
      - meat: 8 oz cooked pork or chicken, chopped
      - carrot: 1/2 cup carrot, finely chopped
      - peas: 1/2 cup frozen peas, thawed
      - rice: 4 cups cold cooked rice, grains separated
      - green_onions: 4 green onions, chopped
      - sprouts: 2 cups bean sprouts
      - soy: 2 Tbsp light soy sauce (or more)
    steps:
      - id: brown
        do: Stir-fry in a wok until nicely browned, 8–10 min; remove; let wok cool slightly
        with: [oil_onion, onion]
      - id: egg_mix
        do: Mix; set aside
        with: [egg, soy_drops, sesame]
      - id: omelet
        do: Swirl oil in wok; add egg and swirl until set; when it puffs, flip briefly; remove and chop small
        with: [egg_mix, oil_egg]
      - id: stir_fry
        do: Heat oil in wok; stir-fry 2 min
        with: [oil_meat, meat, carrot, peas, brown]
      - id: toss
        do: Add; toss to mix; stir-fry 3 min
        with: [stir_fry, rice, green_onions, sprouts]
      - do: Fold in; stir-fry 1 min more
        with: [toss, soy, omelet]
```

---

Subcategory: Stir-Fries
Tags: pork, stovetop, quick, savory, warm
