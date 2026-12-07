# Panzanella (Bread Salad with Summer Vegetables)

![Panzanella (Bread Salad with Summer Vegetables)](<Panzanella (Bread Salad with Summer Vegetables).jpg>)

**Serves:** 6 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://www.midwestliving.com/recipe/panzanella-bread-salad-with-summer-vegetables/>

## Ingredients

- 1/4 pound sugar snap peas
- 2 slices crusty country Italian bread about 1-inch thick
- 1 tablespoon olive oil
- 2 large tomatoes peeled if desired, and cut into 1-inch chunks
- 1 large cucumber peeled halved, seeded, and sliced 1/2-inch thick
- 1/2 cup red bell peppers cut bite-size
- 1/2 small red onion sliced
- cheese cubes (opt)
- bacon (opt)
- smoked turkey (opt) cubed
- Dressing
- 1/4 cup torn fresh basil leaves
- 1/4 cup olive oil
- 2 tablespoons red wine vinegar
- 1 teaspoon Dijon-style mustard
- 1 clove garlic minced
- 1/2 teaspoon sea salt
- 1/8 teaspoon cracked black pepper

## Directions

1. Brush bread slices with 1 tablespoon oil. Toast on a grill or under the broiler until lightly browned, turning once. Cool slightly, then tear bread into 1-inch pieces.
2. In a large serving bowl combine peas, tomatoes, cucumber, sweet peppers, red onion, olives and basil.
3. For dressing: In a small screw-top jar combine the 1/4 cup olive oil, the vinegar, mustard, garlic, 1/2 teaspoon salt and 1/8 teaspoon pepper. Cover and shake well to combine.
4. Add bread and dress salad when ready to serve.

## Grid

```yaml
setup:
  - Heat a grill or broiler
parts:
  - title: Salad
    ingredients:
      - bread: 2 slices crusty country Italian bread, about 1 inch thick
      - bread_oil: 1 Tbsp olive oil
      - peas: 1/4 lb sugar snap peas
      - tomatoes: 2 large tomatoes, peeled if desired, 1-inch chunks
      - cucumber: 1 large cucumber, peeled, halved, seeded, sliced 1/2 inch thick
      - peppers: 1/2 cup red bell peppers, bite-size
      - onion: 1/2 small red onion, sliced
      - olives: Olives
      - basil: 1/4 cup torn fresh basil leaves
      - cheese: Cheese cubes (optional)
      - bacon: Bacon (optional)
      - turkey: Smoked turkey, cubed (optional)
    steps:
      - id: toast
        do: Brush with oil; toast until lightly browned, turning once
        with: [bread, bread_oil]
      - id: tear
        do: Cool slightly; tear into 1-inch pieces
        with: [toast]
      - id: combine
        do: Combine in a large serving bowl
        with: [peas, tomatoes, cucumber, peppers, onion, olives, basil, cheese, bacon, turkey]
      - do: When ready to serve, add the bread and dress the salad
        with: [combine, tear, dressing]
  - title: Dressing
    id: dressing
    ingredients:
      - oil: 1/4 cup olive oil
      - vinegar: 2 Tbsp red wine vinegar
      - mustard: 1 tsp Dijon-style mustard
      - garlic: 1 clove garlic, minced
      - salt: 1/2 tsp sea salt
      - pepper: 1/8 tsp cracked black pepper
    steps:
      - do: Shake in a covered jar to combine
        with: [oil, vinegar, mustard, garlic, salt, pepper]
```

---

Tags: vegetarian, grill, oven, quick, savory, cold
