# Skinny Chicken and Broccoli Alfredo

![Skinny Chicken and Broccoli Alfredo](<Skinny Chicken and Broccoli Alfredo.jpg>)

**Cuisine:** Italian · **Serves:** 4 · **Prep:** 10 min · **Cook:** 20 min · **Total:** 30 min

## Ingredients

- 3 boneless, skinless chicken breasts grilled and cut into chunks (about 2 cups)
- 2 cups roasted broccoli florets
- 8 ounces fettuccine
- 2 tablespoons extra virgin olive oil
- 2 teaspoons minced garlic
- 2 tablespoons flour
- 1 cup fat-free low sodium chicken broth
- >1/4 cup plain FAGE Total 0% greek yogurt
- 1/4 cup skim milk
- 1/4 teaspoon pepper
- 1 pinch ground nutmeg
- 3/4 cup freshly grated Parmesan cheese

## Directions

1. In a pot of boiling, salted water, cook the pasta according to package directions. Drain and set aside.
2. In a medium saucepan, heat the olive oil over medium-low heat. Add garlic and cook, stirring frequently, until the garlic is golden, 1 to 2 minutes.
3. Whisk in the flour until smooth, about 2 minutes. Gradually whisk in the chicken broth, Greek yogurt, milk, pepper and nutmeg. Bring to a low boil, stirring constantly. Lower the heat and simmer, stirring gently, until the mixture thickens, about 3 minutes. Stir in 3/4 cup Parmesan.
4. Add cooked chicken and broccoli to sauce mixture, followed by the cooked pasta. Toss to combine and serve with more Parmesan, if desired.

## Grid

```yaml
parts:
  - ingredients:
      - pasta: 8 oz fettuccine
      - oil: 2 Tbsp extra virgin olive oil
      - garlic: 2 tsp minced garlic
      - flour: 2 Tbsp flour
      - broth: 1 cup fat-free low-sodium chicken broth
      - yogurt: 1/4 cup plain 0% Greek yogurt (FAGE Total)
      - milk: 1/4 cup skim milk
      - pepper: 1/4 tsp pepper
      - nutmeg: Pinch ground nutmeg
      - parmesan: 3/4 cup freshly grated Parmesan
      - chicken: 3 chicken breasts, grilled and cut into chunks (about 2 cups)
      - broccoli: 2 cups roasted broccoli florets
      - parm_extra: More Parmesan, for serving (optional)
    steps:
      - id: cook_pasta
        do: Cook in boiling salted water as on package; drain
        with: [pasta]
      - id: garlic_oil
        do: Heat oil in a medium saucepan, medium-low; cook garlic, stirring, until golden, 1–2 min
        with: [oil, garlic]
      - id: roux
        do: Whisk in until smooth, about 2 min
        with: [garlic_oil, flour]
      - id: sauce
        do: Gradually whisk in; bring to a low boil, stirring; simmer until thick, about 3 min; stir in Parmesan
        with: [roux, broth, yogurt, milk, pepper, nutmeg, parmesan]
      - do: Add chicken and broccoli, then pasta; toss; serve with more Parmesan
        with: [sauce, chicken, broccoli, cook_pasta, parm_extra]
```

---

Subcategory: Pasta
Tags: chicken, stovetop, quick, savory, warm
