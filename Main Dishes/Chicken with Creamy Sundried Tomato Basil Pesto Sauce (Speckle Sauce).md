# Chicken with Creamy Sundried Tomato Basil Pesto Sauce (Speckle Sauce)

![Chicken with Creamy Sundried Tomato Basil Pesto Sauce (Speckle Sauce)](<Chicken with Creamy Sundried Tomato Basil Pesto Sauce (Speckle Sauce).jpg>)

**Cuisine:** Mediterranean · **Serves:** 8 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 8 chicken breasts
- 1 1/2 cups chicken broth
- salt and pepper
- 3/4 cup sun-dried tomato basil pesto
- 3 Tbsp garlic minced
- 4 Tbsp olive oil
- 1 cup red onions or shallots diced
- 3 Tbsp butter
- 1 1/2 cups heavy cream

## Directions

1. Saute onions in 2 tablespoons of the olive oil in a large skillet until onions are translucent. Remove from skillet.
2. Salt and pepper the chicken on both sides. In 2 more tablespoons of olive oil cook the chicken through. Remove from skillet.
3. Add chicken broth, pesto, and garlic to the skillet and whisk to scrape the browned bits into the sauce. Let the sauce reduce for about 3-4 minutes. Turn skillet off. Add butter and cream, stir to combine. Dice chicken if desired or leave whole. Add chicken and onions back to skillet.
4. Serve warm with pasta and vegetables.

## Grid

```yaml
notes:
  - Serve warm with pasta and vegetables.
parts:
  - ingredients:
      - oil_onion: 2 Tbsp olive oil
      - onion: 1 cup red onions or shallots, diced
      - chicken: 8 chicken breasts
      - salt_pepper: Salt and pepper
      - oil_chicken: Remaining 2 Tbsp olive oil
      - broth: 1 1/2 cups chicken broth
      - pesto: 3/4 cup sun-dried tomato basil pesto
      - garlic: 3 Tbsp garlic, minced
      - butter: 3 Tbsp butter
      - cream: 1 1/2 cups heavy cream
    steps:
      - id: saute
        do: Sauté in a large skillet until translucent; remove
        with: [oil_onion, onion]
      - id: cook
        do: Season both sides; cook through in the skillet; remove
        with: [chicken, salt_pepper, oil_chicken]
      - id: reduce
        do: Whisk in the skillet, scraping up browned bits; reduce 3–4 min; turn off heat
        with: [broth, pesto, garlic]
      - id: creamy
        do: Stir in
        with: [reduce, butter, cream]
      - do: Add back to the skillet (dice the chicken if you like)
        with: [creamy, cook, saute]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, savory, warm
