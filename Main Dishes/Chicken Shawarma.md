# Chicken Shawarma

![Chicken Shawarma](<Chicken Shawarma.jpg>)

**Cuisine:** Middle Eastern · **Serves:** 4 · **Prep:** 30 min · **Cook:** 15 min · **Total:** 45 min

**Source:** <http://www.myrecipes.com/recipe/chicken-shawarma>

## Ingredients

- 2 tablespoons fresh lemon juice
- 1 teaspoon curry powder
- 2 teaspoons extravirgin olive oil
- 3/4 teaspoon salt
- 1/2 teaspoon ground cumin
- 3 garlic cloves minced
- 1 pound skinless boneless chicken breast cut into 16 (3-inch) strips
- Sauce:
- 1/2 cup plain 2% reduced-fat Greek yogurt (such as Fage)
- 2 tablespoons tahini
- 2 teaspoons fresh lemon juice
- 1/4 teaspoon salt
- 1 garlic clove minced
- Remaining ingredients:
- Cooking spray
- 4 (6-inch) pitas
- 1 cup chopped romaine lettuce
- 8 (1/4-inch-thick) tomato slices

## Directions

1. Preheat grill to medium-high heat.
2. To prepare chicken, combine first 6 ingredients in a medium bowl. Add chicken to bowl; toss well to coat. Let stand at room temperature 20 minutes.
3. To prepare sauce, combine yogurt and next 4 ingredients (through 1 garlic clove), stirring with a whisk.
4. Thread 2 chicken strips onto each of 8 (12-inch) skewers. Place kebabs on a grill rack coated with cooking spray; grill 4 minutes on each side or until done.
5. Place pitas on grill rack; grill 1 minute on each side or until lightly toasted. Place 1 pita on each of 4 plates; top each serving with 1/4 cup lettuce and 2 tomato slices. Top each serving with 4 chicken pieces; drizzle each serving with 2 tablespoons sauce.
6. Serve with some garlicky, buttery naan or whole wheat pita and enjoy!

## Grid

```yaml
setup:
  - Preheat grill to medium-high heat
notes:
  - Serve with garlicky, buttery naan or whole wheat pita.
parts:
  - title: Chicken
    ingredients:
      - lemon: 2 tablespoons fresh lemon juice
      - curry: 1 teaspoon curry powder
      - oil: 2 teaspoons extra-virgin olive oil
      - salt: 3/4 teaspoon salt
      - cumin: 1/2 teaspoon ground cumin
      - garlic: 3 garlic cloves, minced
      - chicken: 1 pound skinless boneless chicken breast, cut into 16 (3-inch) strips
      - spray: Cooking spray
      - pitas: 4 (6-inch) pitas
      - lettuce: 1 cup chopped romaine lettuce
      - tomato: 8 (1/4-inch-thick) tomato slices
    steps:
      - id: marinade
        do: Combine in a medium bowl
        with: [lemon, curry, oil, salt, cumin, garlic]
      - id: marinate
        do: Toss to coat; let stand 20 min at room temperature
        with: [marinade, chicken]
      - id: grill
        do: Thread 2 strips on each of 8 (12-inch) skewers; grill on a sprayed rack 4 min per side or until done
        with: [marinate, spray]
      - id: toast
        do: Grill 1 min per side or until lightly toasted
        with: [pitas]
      - do: Put 1 pita on each plate; top with 1/4 cup lettuce, 2 tomato slices, 4 chicken pieces, and 2 Tbsp sauce
        with: [grill, toast, lettuce, tomato, sauce]
  - title: Sauce
    id: sauce
    ingredients:
      - yogurt: 1/2 cup plain 2% reduced-fat Greek yogurt (such as Fage)
      - tahini: 2 tablespoons tahini
      - lemon: 2 teaspoons fresh lemon juice
      - salt: 1/4 teaspoon salt
      - garlic: 1 garlic clove, minced
    steps:
      - do: Whisk together
        with: [yogurt, tahini, lemon, salt, garlic]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, grill, savory, warm
