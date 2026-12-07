# Sweet Onion Salad

**Serves:** 1 · **Prep:** 30 min · **Cook:** 45 min · **Total:** 45 min

## Ingredients

### Sugared Pecans

- 2 cups pecans
- 1 egg white
- 1/4 cup sugar

### Salad

- Mixed baby greens
- 1 pkg (3oz) feta cheese
- craisins
- apples Sliced, tossed in lemon juice
- 2 cups sugared pecans

### Dressing

- 1/4 red onion chopped
- 3/4 cup oil
- 1/3 cup white vinegar
- 1/4 cup sugar

## Directions

1. Mix Sugared Pecan ingredients together and spread on sheet. Bake at 300 degrees for 15-20 minutes, stir half way through, can add cinnamon if desired in with the sugar.
2. Mix Dressing Ingredients in blender
3. Combine salad ingredients, serve dressing on the side

## Grid

```yaml
setup:
  - Preheat oven to 300°F
parts:
  - title: Sugared Pecans
    id: pecans
    ingredients:
      - raw_pecans: 2 cups pecans
      - egg_white: 1 egg white
      - sugar: 1/4 cup sugar
      - cinnamon: Cinnamon (optional)
    steps:
      - do: Mix; spread on a sheet; bake 300°F 15–20 min, stirring halfway
        with: [raw_pecans, egg_white, sugar, cinnamon]
  - title: Dressing
    id: dressing
    ingredients:
      - onion: 1/4 red onion, chopped
      - oil: 3/4 cup oil
      - vinegar: 1/3 cup white vinegar
      - sugar: 1/4 cup sugar
    steps:
      - do: Mix in a blender
        with: [onion, oil, vinegar, sugar]
  - title: Salad
    ingredients:
      - greens: Mixed baby greens
      - feta: 1 (3 oz) package feta cheese
      - craisins: Craisins
      - apples: Apples, sliced and tossed in lemon juice
    steps:
      - id: toss
        do: Combine
        with: [greens, feta, craisins, apples, pecans]
      - do: Serve with the dressing on the side
        with: [toss, dressing]
```

---

Subcategory: Green Salads
Tags: vegetarian, oven, quick, sweet, savory, cold
