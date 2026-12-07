# Tater Tot Casserole

![Tater Tot Casserole](<Tater Tot Casserole.jpg>)

**Serves:** 8 · **Prep:** 15 min · **Cook:** 45 min · **Total:** 1 hr

## Ingredients

- 2 8 oz cans cream of chicken soup
- 1 tsp garlic powder
- 1/2 tsp onion powder
- 1/2 tsp salt
- 1 32 oz bag frozen tater tots
- 2 cups frozen broccoli pieces
- 2 cups shredded cheddar cheese
- 2 cups chicken cooked, cubed

## Directions

1. In a large mixing bowl, combine cream soup and seasonings. Add tater tots and remaining ingredients, mix again. Pour in 9x13 pan. Bake at 350 for 45 minutes.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
parts:
  - ingredients:
      - soup: 2 (8 oz) cans cream of chicken soup
      - garlic: 1 tsp garlic powder
      - onion: 1/2 tsp onion powder
      - salt: 1/2 tsp salt
      - tots: 1 (32 oz) bag frozen tater tots
      - broccoli: 2 cups frozen broccoli pieces
      - cheese: 2 cups shredded cheddar cheese
      - chicken: 2 cups cooked chicken, cubed
    steps:
      - id: season
        do: Combine in a large bowl
        with: [soup, garlic, onion, salt]
      - id: mix
        do: Add; mix again
        with: [season, tots, broccoli, cheese, chicken]
      - do: Pour into a 9x13 pan; bake 350°F 45 min
        with: [mix]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, oven, savory, warm
