# Roasted Vegetables

**Serves:** 1 · **Prep:** 30 min · **Cook:** 1 hr · **Total:** 1 hr

## Ingredients

- 4 medium russet potatoes cut in 1 1/2 inch chunks
- 2 Tbsp olive oil
- 2 medium carrots peeled and julienne
- 1 tsp seasoned salt
- 1 or 2 parsnips peeled and julienne
- 1/4 tsp marjoram
- 1 red onion cut in 8 parts
- 1/4 tsp pepper
- 1 medium green bell pepper cut in 8 parts

## Directions

1. Place all vegetables in a large bowl. Combine oil and seasoning, coat vegetables. Spread into 9x13 baking dish. Bake at 450 for 45 minutes, stirring halfway through.

## Grid

```yaml
setup:
  - Preheat oven to 450°F
parts:
  - ingredients:
      - potatoes: 4 medium russet potatoes, in 1 1/2-inch chunks
      - carrots: 2 medium carrots, peeled and julienned
      - parsnips: 1 or 2 parsnips, peeled and julienned
      - onion: 1 red onion, cut in 8 parts
      - bell_pepper: 1 medium green bell pepper, cut in 8 parts
      - oil: 2 Tbsp olive oil
      - salt: 1 tsp seasoned salt
      - marjoram: 1/4 tsp marjoram
      - pepper: 1/4 tsp pepper
    steps:
      - id: veg
        do: Place in a large bowl
        with: [potatoes, carrots, parsnips, onion, bell_pepper]
      - id: seasoning
        do: Combine
        with: [oil, salt, marjoram, pepper]
      - id: coat
        do: Toss to coat
        with: [veg, seasoning]
      - do: Spread in a 9x13 dish; bake 450°F 45 min, stirring halfway
        with: [coat]
```

---

Subcategory: Vegetables
Tags: vegetarian, oven, savory, warm
