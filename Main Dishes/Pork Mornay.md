# Pork Mornay

![Pork Mornay](<Pork Mornay.jpg>)

Kevin’s favorite from Betty Crocker's Cookbook. Goes great with mashed potatoes and steamed broccoli.

**Serves:** 6 · **Prep:** 30 min · **Cook:** 1 hr 30 min · **Total:** 1 hr 30 min

## Ingredients

- 6 pork cube steaks
- 2 Tbsp water
- 2 eggs beaten
- 6 Tbsp tomato sauce or ketchup
- 2/3 cup seasoned bread crumbs
- 3 Tbsp vegetable oil
- Paprika

### Mornay Sauce

- 2 tsp butter
- 1/4 cup chicken broth
- 2 tsp flour
- 1/4 cup half-and-half
- 1 dash salt
- 1/4 cup shredded cheddar cheese
- 1 dash ground nutmeg
- 1 dash cayenne red pepper

## Directions

1. Dip pork steaks into egg; coat with bread crumbs. Heat oil in 10 inch skillet. Fry pork over medium high heat until brown. Add water. Spoon 1 Tbsp tomato sauce or ketchup onto each pork steak; reduce heat. Cover and cook until done, about 30 minutes. Plate steaks, top with Mornay sauce. Sprinkle with paprika.
2. Mornay Sauce:
3. Heat butter in small saucepan until melted. Blend in flour, salt, nutmeg, and cayenne. Cook over low heat, stirring constantly, until mixture is smooth and bubbly. Immediately stir in broth and half-and-half. Heat to boiling, stirring constantly. Boil and stir 1 minute. Stir in cheese until melted.
4. *I like to make a double or triple batch of the Mornay Sauce and freeze it ahead for next time.

## Grid

```yaml
notes:
  - I like to make a double or triple batch of the Mornay sauce and freeze it ahead for next time.
parts:
  - title: Pork
    ingredients:
      - pork: 6 pork cube steaks
      - eggs: 2 eggs, beaten
      - crumbs: 2/3 cup seasoned bread crumbs
      - oil: 3 Tbsp vegetable oil
      - water: 2 Tbsp water
      - tomato: 6 Tbsp tomato sauce or ketchup
      - paprika: Paprika
    steps:
      - id: coat
        do: Dip in egg; coat with crumbs
        with: [pork, eggs, crumbs]
      - id: fry
        do: Heat oil in a 10-inch skillet; fry on medium-high until brown
        with: [coat, oil]
      - id: braise
        do: Add water; spoon 1 Tbsp sauce onto each steak; reduce heat, cover, cook until done, about 30 min
        with: [fry, water, tomato]
      - do: Plate; top with Mornay sauce; sprinkle with paprika
        with: [braise, mornay, paprika]
  - title: Mornay sauce
    id: mornay
    ingredients:
      - butter: 2 tsp butter
      - flour: 2 tsp flour
      - salt: Dash salt
      - nutmeg: Dash ground nutmeg
      - cayenne: Dash cayenne red pepper
      - broth: 1/4 cup chicken broth
      - half: 1/4 cup half-and-half
      - cheese: 1/4 cup shredded cheddar cheese
    steps:
      - id: melt
        do: Melt in a small saucepan
        with: [butter]
      - id: roux
        do: Blend in; cook on low, stirring, until smooth and bubbly
        with: [melt, flour, salt, nutmeg, cayenne]
      - id: boil
        do: Stir in right away; bring to a boil, stirring; boil and stir 1 min
        with: [roux, broth, half]
      - do: Stir in until melted
        with: [boil, cheese]
```

---

Subcategory: Meat - Other
Tags: pork, stovetop, fried, savory, warm, make-ahead
