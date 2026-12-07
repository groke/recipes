# Meatloaf

Golden on the outside, tender on the inside.

**Cuisine:** American · **Serves:** 8 · **Prep:** 15 min · **Cook:** 50 min · **Total:** 1 hr 5 min

## Ingredients

- 2 pounds ground beef
- 1 cup milk
- 1 egg
- 1 Tbsp Worcestershire sauce
- 1 tsp garlic minced
- 3/4 cup celery minced
- 3/4 cup sweet onion minced
- 1 1/2 tsp Real salt
- 2 cups Italian seasoned panko crumbs

## Directions

1. Crack the egg into a mixing bowl, scrabble with a fork. Add all ingredients except bread crumbs, mix well. Add as much of the panko crumbs as needed, mixing them in.
2. Line a 9x13 pan with no-stick aluminum foil. Shape meat mixture into 4 to 8 small loaves.
3. Bake at 375 for 45 minutes.
4. Goes great with mashed potatoes and brown gravy.

## Grid

```yaml
setup:
  - Preheat oven to 375°F
  - Line a 9x13 pan with nonstick foil
notes:
  - Goes great with mashed potatoes and brown gravy.
parts:
  - ingredients:
      - egg: 1 egg
      - beef: 2 lbs ground beef
      - milk: 1 cup milk
      - worcestershire: 1 Tbsp Worcestershire sauce
      - garlic: 1 tsp minced garlic
      - celery: 3/4 cup minced celery
      - onion: 3/4 cup minced sweet onion
      - salt: 1 1/2 tsp Real salt
      - panko: 2 cups Italian seasoned panko crumbs
    steps:
      - id: mix
        do: Beat egg in a bowl with a fork; add the rest; mix well
        with: [egg, beef, milk, worcestershire, garlic, celery, onion, salt]
      - id: crumbs
        do: Mix in as much as needed
        with: [mix, panko]
      - id: shape
        do: Shape into 4 to 8 small loaves in the pan
        with: [crumbs]
      - do: Bake 375°F 45 min
        with: [shape]
```

---

Subcategory: Meatloaf
Tags: beef, oven, savory, warm
