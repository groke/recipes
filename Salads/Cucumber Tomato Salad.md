# Cucumber Tomato Salad

![Cucumber Tomato Salad](<Cucumber Tomato Salad.jpg>)

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 3 medium cucumbers peeled and diced
- 3 tomatoes cut into wedges
- 1 can olives (optional) halved
- 1 medium onion sliced
- 1/4 cup fresh basil pieces

### Dressing

- 1/4 cup olive oil
- 3 Tbsp apple cider vinegar
- 1 Tbsp balsamic vinegar
- 1/2 tsp oregano
- 1/8 cup sugar
- 1/2 tsp salt
- pepper to taste

## Directions

1. Mix dressing ingredients together and set aside. Toss together salad ingredients then pour dressing over and mix well. Chill for two hours before serving.

## Grid

```yaml
parts:
  - title: Salad
    ingredients:
      - cucumbers: 3 medium cucumbers, peeled and diced
      - tomatoes: 3 tomatoes, cut into wedges
      - olives: 1 can olives, halved (optional)
      - onion: 1 medium onion, sliced
      - basil: 1/4 cup fresh basil pieces
    steps:
      - id: toss
        do: Toss together
        with: [cucumbers, tomatoes, olives, onion, basil]
      - do: Pour dressing over; mix well; chill 2 hr before serving
        with: [toss, dressing]
  - title: Dressing
    id: dressing
    ingredients:
      - oil: 1/4 cup olive oil
      - cider: 3 Tbsp apple cider vinegar
      - balsamic: 1 Tbsp balsamic vinegar
      - oregano: 1/2 tsp oregano
      - sugar: 1/8 cup sugar
      - salt: 1/2 tsp salt
      - pepper: Pepper to taste
    steps:
      - do: Mix; set aside
        with: [oil, cider, balsamic, oregano, sugar, salt, pepper]
```

---

Subcategory: Vegetable Salads
Tags: vegetarian, no-cook, savory, cold, make-ahead
