# Bang Bang Chicken

![Bang Bang Chicken](<Bang Bang Chicken.jpg>)

**Serves:** 4 · **Prep:** 20 min · **Cook:** 15 min · **Total:** 35 min

**Source:** <http://damndelicious.net/2014/06/06/bang-bang-chicken/>

## Ingredients

### Chicken

- 1/2 cup Canola Oil
- 1 cup Buttermilk
- 3/4 cup All purpose flour
- 1/2 cup Corn starch
- 1 large Egg
- 1 tablespoon Hot sauce
- Salt and pepper to taste
- 1 pound Chicken breasts boneless and skinless cut into 1-inch chunks
- 1 cup Panko breadcrumbs
- Fresh parsley chopped finely

### Sauce

- 1/4 cup Mayonnaise
- 2 tablespoons Sweet chili sauce
- 1 tablespoon Honey
- 2 teaspoons Frank's Hot Sauce

## Directions

1. To make the sauce, whisk together mayonnaise, sweet chili sauce, honey and hot sauce; set aside.
2. Heat canola oil in a large skillet over medium high heat
3. Whisk together buttermilk, flour, cornstarch, egg, hot sauce, salt and pepper, to taste
4. Dip chicken into buttermilk mixture, then dredge in Panko
5. Pan fry chicken until evenly golden and crispy
6. Drain onto paper towels
7. Drizzle with sauce and parsley; serve

## Grid

```yaml
parts:
  - title: Chicken
    ingredients:
      - buttermilk: 1 cup buttermilk
      - flour: 3/4 cup all-purpose flour
      - cornstarch: 1/2 cup cornstarch
      - egg: 1 large egg
      - hot_sauce: 1 Tbsp hot sauce
      - salt_pepper: Salt and pepper to taste
      - chicken: 1 lb boneless skinless chicken breasts, 1-inch chunks
      - panko: 1 cup Panko breadcrumbs
      - oil: 1/2 cup canola oil
      - parsley: Fresh parsley, finely chopped
    steps:
      - id: batter
        do: Whisk together
        with: [buttermilk, flour, cornstarch, egg, hot_sauce, salt_pepper]
      - id: coat
        do: Dip chicken in batter, then dredge in Panko
        with: [batter, chicken, panko]
      - id: fry
        do: Heat oil in a large skillet, medium-high; pan fry until golden and crispy; drain on paper towels
        with: [coat, oil]
      - do: Drizzle with sauce and parsley; serve
        with: [fry, sauce, parsley]
  - title: Sauce
    id: sauce
    ingredients:
      - mayo: 1/4 cup mayonnaise
      - chili: 2 Tbsp sweet chili sauce
      - honey: 1 Tbsp honey
      - franks: 2 tsp Frank's Hot Sauce
    steps:
      - do: Whisk together; set aside
        with: [mayo, chili, honey, franks]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, fried, quick, savory, warm
