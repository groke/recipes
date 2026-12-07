# Mandarin Salad

![Mandarin Salad](<Mandarin Salad.jpg>)

Betty Crocker

**Serves:** 5 · **Prep:** 20 min · **Cook:** 30 min · **Total:** 20 min

## Ingredients

- 1/4 cup sliced almonds
- 1 Tbsp plus 1 tsp sugar
- 1 11 oz can mandarin oranges
- 1/4 head lettuce
- 1/4 bunch romaine
- 2 medium stalks celery diced
- 2 green onions sliced
- Sweet and Sour Dressing:
- 1/4 cup vegetable oil
- 1/2 tsp salt
- 2 Tbsp sugar
- 1 dash pepper
- 2 Tbsp apple cider vinegar
- 1 Tbsp fresh parsley minced

## Directions

1. Set out a large piece of waxed or parchment paper.
2. Cook almonds and sugar over low heat, stirring constantly, until sugar is melted and almonds are coated. Keep the heat on low so it doesn't burn. Immediately spread almonds over waxed or parchment paper. Let cool then break into bite size pieces.
3. Wash and dry lettuces, then cut or tear into bite size pieces. (Tearing allows the lettuce to last longer). Add celery, onions, and oranges.
4. Blend dressing ingredients all together, pour over salad.
5. Toss until salad greens and oranges are well coated. Serve immediately. Garnish with almonds.
6. Variation: fresh mandarins, canned or fresh pineapple chunks, chow mein noodles

## Grid

```yaml
setup:
  - Set out a large piece of waxed or parchment paper
notes:
  - Tearing the lettuce instead of cutting helps it last longer.
  - "Variations: fresh mandarins, canned or fresh pineapple chunks, chow mein noodles."
parts:
  - title: Candied almonds
    id: almonds
    ingredients:
      - sliced_almonds: 1/4 cup sliced almonds
      - sugar: 1 Tbsp plus 1 tsp sugar
    steps:
      - id: candy
        do: Cook over low heat, stirring constantly, until sugar melts and coats the almonds
        with: [sliced_almonds, sugar]
      - do: Spread on the paper at once; cool; break into bite-size pieces
        with: [candy]
  - title: Sweet and sour dressing
    id: dressing
    ingredients:
      - oil: 1/4 cup vegetable oil
      - salt: 1/2 tsp salt
      - sugar: 2 Tbsp sugar
      - pepper: 1 dash pepper
      - vinegar: 2 Tbsp apple cider vinegar
      - parsley: 1 Tbsp fresh parsley, minced
    steps:
      - do: Blend together
        with: [oil, salt, sugar, pepper, vinegar, parsley]
  - title: Salad
    ingredients:
      - lettuce: 1/4 head lettuce
      - romaine: 1/4 bunch romaine
      - celery: 2 medium stalks celery, diced
      - onions: 2 green onions, sliced
      - oranges: 1 (11 oz) can mandarin oranges
    steps:
      - id: greens
        do: Wash, dry, and cut or tear into bite-size pieces
        with: [lettuce, romaine]
      - id: salad
        do: Add
        with: [greens, celery, onions, oranges]
      - id: tossed
        do: Pour over; toss until well coated
        with: [salad, dressing]
      - do: Garnish; serve immediately
        with: [tossed, almonds]
```

---

Subcategory: Green Salads
Tags: vegetarian, stovetop, quick, sweet, savory, cold
