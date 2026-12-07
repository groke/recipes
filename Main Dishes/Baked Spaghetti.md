# Baked Spaghetti

![Baked Spaghetti](<Baked Spaghetti.jpg>)

**Cuisine:** Italian · **Serves:** 6 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://www.food.com/recipe/classic-baked-spaghetti-32731>

## Ingredients

- 8 ounces thin spaghetti
- 1 lb ground beef
- 1 teaspoon minced garlic
- 1 can spaghetti sauce
- 2 cups finely shredded mild cheddar cheese
- 1 tablespoon oregano

## Directions

1. Preheat oven to 350. Cook noodles in boiling water; drain. Meanwhile, brown ground beef and garlic over medium heat; drain. Combine browned ground beef, spaghetti sauce, and oregano. Spray a casserole dish with cooking spray. Place 1/3 of noodles in bottom of dish. Top with 1/3 of spaghetti sauce mixture, and 1/3 of cheese. Repeat twice, ending with cheddar cheese. Bake at 350 for 25-30 minutes.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Spray a casserole dish with cooking spray
parts:
  - ingredients:
      - spaghetti: 8 oz thin spaghetti
      - beef: 1 lb ground beef
      - garlic: 1 tsp minced garlic
      - sauce: 1 can spaghetti sauce
      - oregano: 1 Tbsp oregano
      - cheese: 2 cups finely shredded mild cheddar
    steps:
      - id: noodles
        do: Cook in boiling water; drain
        with: [spaghetti]
      - id: brown
        do: Brown over medium heat; drain
        with: [beef, garlic]
      - id: meat_sauce
        do: Combine
        with: [brown, sauce, oregano]
      - do: Layer 1/3 each of noodles, sauce and cheese three times, ending with cheese; bake 350°F 25–30 min
        with: [noodles, meat_sauce, cheese]
```

---

Subcategory: Pasta
Tags: beef, oven, stovetop, savory, warm
