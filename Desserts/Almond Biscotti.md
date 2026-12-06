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

1. Divide dough in half. On floured board, roll each half into a log 1 ½ inch in diameter and 12 inches long. Bake on ungreased cookie sheet at 325 for 30 minutes. Let cool for 30 minutes on wire rack.
2. Cut logs on diagonal into ½ inch slices. Bake at 250 for 10 minutes. Flip and bake 10 more minutes.

## Grid

```yaml
setup:
  - Preheat oven to 325°F
parts:
  - ingredients:
      - butter: 1/4 lb unsalted butter
      - sugar: 1 cup sugar
      - eggs: 3 eggs
      - vanilla: 1 Tbsp vanilla
      - almond_ext: 1/2 tsp almond extract
      - lemon_juice: 2 Tbsp lemon juice
      - lemon_peel: 1 grated lemon peel
      - flour: 3 cups all-purpose flour
      - bp: 1 Tbsp baking powder
      - salt: 3/4 tsp salt
      - almonds: 1 cup slivered almonds
    steps:
      - id: dough
        do: Mix into a dough
        with: [butter, sugar, eggs, vanilla, almond_ext, lemon_juice, lemon_peel, flour, bp, salt, almonds]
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
