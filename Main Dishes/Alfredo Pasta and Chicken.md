# Alfredo Pasta and Chicken

![Alfredo Pasta and Chicken](<Alfredo Pasta and Chicken.jpg>)

**Serves:** 4 · **Prep:** 10 min · **Cook:** 15 min · **Total:** 25 min

## Ingredients

- 10 oz. Pasta cooked
- 1 cup heavy cream or whole milk
- 1/2 cup unsalted butter not margarine
- salt and pepper to taste
- 2 oz Parmesan cheese grated
- 2 chicken breasts cooked

## Directions

1. Melt butter over medium low heat (a 5 on electric stovetop setting). Add cream, whisk together. Add cheese, continue whisking. Salt and pepper. Serve immediately over hot, drained pasta. Add cooked chicken and broccoli for variety.
2. *Purchase ungrated cheese for this recipe. Pre-grated cheeses are coated with a powder to keep the shreds from sticking to each other but this powder prevents the cheese from melting properly.

## Grid

```yaml
notes:
  - Buy ungrated cheese. Pre-grated cheese is coated with a powder that keeps it from melting properly.
  - Add cooked broccoli for variety.
parts:
  - ingredients:
      - butter: 1/2 cup unsalted butter (not margarine)
      - cream: 1 cup heavy cream or whole milk
      - parmesan: 2 oz Parmesan cheese, grated
      - salt_pepper: Salt and pepper to taste
      - pasta: 10 oz pasta, cooked and drained
      - chicken: 2 chicken breasts, cooked
    steps:
      - id: melt
        do: Melt over medium-low heat
        with: [butter]
      - id: sauce
        do: Whisk in
        with: [melt, cream]
      - id: cheese
        do: Whisk in; season
        with: [sauce, parmesan, salt_pepper]
      - do: Serve at once over the hot pasta, with the chicken
        with: [cheese, pasta, chicken]
```

---

Subcategory: Pasta
Tags: chicken, stovetop, quick, savory, warm
