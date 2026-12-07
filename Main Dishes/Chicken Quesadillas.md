# Chicken Quesadillas

![Chicken Quesadillas](<Chicken Quesadillas.jpg>)

**Cuisine:** Mexican · **Serves:** 6 · **Prep:** 20 min · **Cook:** 30 min · **Total:** 20 min

## Ingredients

- 1 Chicken breast cooked
- cumin
- 6 large tortillas
- seasoned salt
- 1 small can green chilies
- chili powder
- 3 Tbsp butter
- 1 1/2 cups shredded cheese

## Directions

1. Shred chicken with a fork. Sprinkle with seasoned salt, chili powder, and cumin to desired taste.
2. Melt 1 Tbsp of butter in skillet, spreading it to the size of a tortilla.
3. Place one tortilla on melted butter, add chicken, ½ cup cheddar, and as much as 1/3 of the green chilies, and top with a second tortilla.
4. Flip like a pancake once cheese is melted enough to keep the two tortillas together, about 1 or 2 minutes on each side.
5. Remove to cutting board. Cut with a pizza cutter or large knife. Repeat with remaining ingredients.

## Grid

```yaml
parts:
  - ingredients:
      - chicken: 1 chicken breast, cooked
      - seasoned_salt: Seasoned salt
      - chili: Chili powder
      - cumin: Cumin
      - butter: 3 Tbsp butter
      - tortillas: 6 large tortillas
      - cheese: 1 1/2 cups shredded cheese
      - chiles: 1 small can green chilies
    steps:
      - id: season
        do: Shred with a fork; season to taste
        with: [chicken, seasoned_salt, chili, cumin]
      - id: melt
        do: Melt 1 Tbsp in a skillet, spread to tortilla size
        with: [butter]
      - id: build
        do: Lay a tortilla in the butter; add 1/3 of the chicken, 1/2 cup cheese, up to 1/3 of the chilies; top with a second tortilla
        with: [melt, tortillas, season, cheese, chiles]
      - id: cook
        do: Flip once the cheese holds it together; 1–2 min per side
        with: [build]
      - do: Cut with a pizza cutter; repeat to make 3
        with: [cook]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, quick, savory, warm
