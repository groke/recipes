# Almond Biscotti

![Almond Biscotti](<Almond Biscotti.jpg>)

One of Grandma Theresa's favorites that we make for her each Christmas

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 cup slivered almonds
- 1 cup sugar
- 3 cup all-purpose flour
- 3 eggs
- 1 Tbsp baking powder
- 2 Tbsp lemon juice
- 3/4 tsp salt
- 1 Tbsp vanilla
- 1/4 lb Unsalted butter
- 1/2 tsp almond extract
- 1 grated lemon peel

## Directions

1. Cream the butter and sugar until light. *(Steps 1–4 are reconstructed; the original card started at step 5.)*
2. Beat in the eggs one at a time, then the lemon juice, lemon peel, vanilla and almond extract.
3. In another bowl, whisk the flour, baking powder and salt. Stir into the butter mixture until a dough forms.
4. Stir in the almonds.
5. Divide dough in half. On floured board, roll each half into a log 1 ½ inch in diameter and 12 inches long. Bake on ungreased cookie sheet at 325 for 30 minutes. Let cool for 30 minutes on wire rack.
6. Cut logs on diagonal into ½ inch slices. Bake at 250 for 10 minutes. Flip and bake 10 more minutes.

## Grid

```yaml
setup:
  - Preheat oven to 325°F
notes:
  - The original card was missing the mixing steps. The Dough table is reconstructed from similar butter-based biscotti recipes.
parts:
  - title: Dough
    id: dough
    ingredients:
      - butter: 1/4 lb unsalted butter
      - sugar: 1 cup sugar
      - eggs: 3 eggs
      - lemon_juice: 2 Tbsp lemon juice
      - lemon_peel: 1 grated lemon peel
      - vanilla: 1 Tbsp vanilla
      - almond_ext: 1/2 tsp almond extract
      - flour: 3 cups all-purpose flour
      - bp: 1 Tbsp baking powder
      - salt: 3/4 tsp salt
      - almonds: 1 cup slivered almonds
    steps:
      - id: cream
        do: Cream until light
        with: [butter, sugar]
      - id: wet
        do: Beat in eggs one at a time, then the rest
        with: [cream, eggs, lemon_juice, lemon_peel, vanilla, almond_ext]
      - id: dry
        do: Whisk together
        with: [flour, bp, salt]
      - id: mix
        do: Stir together into a dough
        with: [wet, dry]
      - do: Stir in
        with: [mix, almonds]
  - title: Biscotti
    steps:
      - id: logs
        do: Divide in half; on a floured board roll each into a log 1 1/2 in. thick and 12 in. long
        with: [dough]
      - id: bake
        do: Bake on an ungreased sheet 325°F 30 min; cool 30 min on a rack
        with: [logs]
      - id: slice
        do: Cut on the diagonal into 1/2-in. slices
        with: [bake]
      - do: Bake 250°F 10 min; flip, bake 10 min more
        with: [slice]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, sweet, make-ahead
