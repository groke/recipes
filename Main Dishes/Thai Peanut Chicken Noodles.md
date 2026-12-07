# Thai Peanut Chicken Noodles

![Thai Peanut Chicken Noodles](<Thai Peanut Chicken Noodles.jpg>)

**Serves:** 4 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://damndelicious.net/2017/03/06/thai-peanut-chicken-noodles/>

## Ingredients

- 2 (5.6-ounce) packages refrigerated Yaki-Soba seasoning sauce packets discarded
- 1 tablespoon olive oil
- 2 boneless, skinless chicken breasts cut into 1-inch chunks
- 2 cups shredded cabbage
- 2 carrots, peeled and shredded
- 2 green onions thinly sliced
- 1/4 cup fresh cilantro leaves
- 2 tablespoons chopped peanuts
- 1/4 cup peanut butter
- 1/4 cup reduced sodium soy sauce
- 3 cloves garlic minced
- 2 tablespoon honey
- 1 tablespoon freshly grated ginger
- 1 tablespoon rice vinegar
- 1 teaspoon sesame oil
- 1 teaspoon Sriracha optional

## Directions

1. In a medium bowl, whisk together peanut butter, soy sauce, garlic, honey, ginger, vinegar, sesame oil and Sriracha, if using; set aside. In a large pot of boiling water, add Yaki-Soba until loosened, about 1-2 minutes; drain well. Heat olive oil in a large skillet over medium heat. Add chicken to skillet and cook until golden, about 3-4 minutes. Stir in cabbage, carrots and green onions until heated through, about 1 minute. Stir in Yaki-Soba and peanut butter mixture until well combined, about 2 minutes. Serve immediately, garnished with cilantro and peanuts, if desired.

## Grid

```yaml
parts:
  - title: Noodles
    ingredients:
      - yakisoba: 2 (5.6 oz) packages refrigerated Yaki-Soba, seasoning packets discarded
      - oil: 1 Tbsp olive oil
      - chicken: 2 boneless skinless chicken breasts, 1-inch chunks
      - cabbage: 2 cups shredded cabbage
      - carrots: 2 carrots, peeled and shredded
      - onions: 2 green onions, thinly sliced
      - cilantro: 1/4 cup fresh cilantro leaves
      - peanuts: 2 Tbsp chopped peanuts
    steps:
      - id: loosen
        do: Add to a large pot of boiling water until loosened, 1–2 min; drain well
        with: [yakisoba]
      - id: brown
        do: Heat oil in a large skillet, medium; cook chicken until golden, 3–4 min
        with: [oil, chicken]
      - id: veg
        do: Stir in until heated through, about 1 min
        with: [brown, cabbage, carrots, onions]
      - id: combine
        do: Stir in until well combined, about 2 min
        with: [veg, loosen, sauce]
      - do: Garnish and serve right away
        with: [combine, cilantro, peanuts]
  - title: Peanut sauce
    id: sauce
    ingredients:
      - pb: 1/4 cup peanut butter
      - soy: 1/4 cup reduced-sodium soy sauce
      - garlic: 3 cloves garlic, minced
      - honey: 2 Tbsp honey
      - ginger: 1 Tbsp freshly grated ginger
      - vinegar: 1 Tbsp rice vinegar
      - sesame: 1 tsp sesame oil
      - sriracha: 1 tsp Sriracha (optional)
    steps:
      - do: Whisk together in a medium bowl; set aside
        with: [pb, soy, garlic, honey, ginger, vinegar, sesame, sriracha]
```

---

Subcategory: Stir-Fries
Tags: chicken, stovetop, quick, savory, warm
