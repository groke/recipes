# Yaki Udon Noodles Stir Fry

![Yaki Udon Noodles Stir Fry](<Yaki Udon Noodles Stir Fry.jpg>)

**Serves:** 4 servings · **Prep:** 15 min · **Cook:** 10 min · **Total:** 30 min

**Source:** <https://theflavoursofkitchen.com/yaki-udon-noodles-stir-fry/>

## Ingredients

- 2 tbsp peanut oil or neutral cooking oil
- 2 servings udon noodles (500 g)
- 250 g ground pork
- 1/2 medium onion, sliced
- 2 cloves garlic, minced
- 2 cups cabbage
- 1 carrot
- 2-3 baby bok choy

### Stir Fry Sauce

- 3 tbsp soy sauce
- 2 tbsp oyster sauce
- 1 tbsp mirin
- 1 1/2 tbsp brown sugar
- 1 1/2 tsp rice wine vinegar
- 1 tsp gochugaru (Korean chili flakes) or red pepper flakes, optional

## Directions

1. Sauce: shake together soy sauce, oyster sauce, mirin, brown sugar, rice wine vinegar and gochugaru in a jar.
2. Julienne the cabbage and carrot. Roughly chop the bok choy stems and leaves.
3. Cook udon per the package (for vacuum-packed cakes, soak in hot water 10 minutes and gently separate). Drain.
4. Heat oil in a large wok over medium-high. Add pork and 2 tbsp sauce; cook 4-5 minutes, breaking up lumps.
5. Add garlic and onion; cook about 1 minute.
6. Add cabbage and carrot; toss on high heat 2-3 minutes, until tender but still crunchy.
7. Add noodles, bok choy and the rest of the sauce. Toss on high heat until coated and hot.
8. Garnish with green onion (and sesame seeds) to serve.

## Grid

```yaml
parts:
  - title: Stir fry sauce
    id: sauce
    ingredients:
      - soy: 3 Tbsp soy sauce
      - oyster: 2 Tbsp oyster sauce
      - mirin: 1 Tbsp mirin
      - brown_sugar: 1 1/2 Tbsp brown sugar
      - vinegar: 1 1/2 tsp rice wine vinegar
      - gochugaru: 1 tsp gochugaru or red pepper flakes (optional)
    steps:
      - do: Shake together in a jar
        with: [soy, oyster, mirin, brown_sugar, vinegar, gochugaru]
  - title: Stir fry
    ingredients:
      - oil: 2 Tbsp peanut or neutral oil
      - pork: 250 g ground pork
      - garlic: 2 cloves garlic, minced
      - onion: 1/2 medium onion, sliced
      - cabbage: 2 cups cabbage
      - carrot: 1 carrot
      - udon: 2 servings udon noodles (500 g)
      - bok_choy: 2–3 baby bok choy
      - green_onion: Green onion
      - sesame: Sesame seeds (optional)
    steps:
      - id: pork_cook
        do: Heat oil in a wok over medium-high; add pork and 2 Tbsp of the sauce; cook 4–5 min, breaking up lumps
        with: [oil, pork, sauce]
      - id: aromatics
        do: Add; cook about 1 min
        with: [pork_cook, garlic, onion]
      - id: julienne
        do: Julienne
        with: [cabbage, carrot]
      - id: veg
        do: Add; toss on high 2–3 min, until tender but crunchy
        with: [aromatics, julienne]
      - id: noodles
        do: Cook per package (soak vacuum-packed cakes in hot water 10 min and separate); drain
        with: [udon]
      - id: chop
        do: Roughly chop stems and leaves
        with: [bok_choy]
      - id: toss
        do: Add with the rest of the sauce; toss on high until coated and hot
        with: [veg, noodles, chop]
      - do: Garnish
        with: [toss, green_onion, sesame]
```

---

Tags: pork, stovetop, quick, savory, warm
