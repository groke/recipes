# Skinny Chicken Cordon Bleu Bake

**Serves:** 1 · **Prep:** 15 min · **Cook:** 15 min · **Total:** 30 min

**Source:** <https://www.justapinch.com/recipes/skinny-chicken-cordon-bleu-bake.html>

## Ingredients

- 2 cups cooked chicken cut into chunks
- 2 cups diced ham
- 1 box Stuffing Mix
- 1 cup shredded swiss cheese (2% milk Swiss works)
- 1/4 cup reduced fat shredded cheddar
- 1 cup non fat milk
- 1 can cream of chicken soup (fat-free works)
- 1 tsp. salt
- 1 tsp. pepper

## Directions

1. Heat oven to 350°F and spray a casserole dish with nonstick spray.
2. Make the stuffing per the package. In a bowl, mix the soup and milk.
3. Spread chicken in the dish; season with salt and pepper. Layer ham and swiss cheese on top.
4. Pour the soup mixture over, top with stuffing, and sprinkle with cheddar.
5. Cover with foil and bake 35-40 minutes, uncovering for the last 10 so the cheese melts.

## Grid

```yaml
setup:
  - Heat oven to 350°F
  - Spray a casserole dish with nonstick spray
parts:
  - ingredients:
      - stuffing: 1 box stuffing mix
      - soup: 1 can cream of chicken soup (fat-free works)
      - milk: 1 cup nonfat milk
      - chicken: 2 cups cooked chicken, in chunks
      - salt: 1 tsp salt
      - pepper: 1 tsp pepper
      - ham: 2 cups diced ham
      - swiss: 1 cup shredded Swiss cheese (2% milk works)
      - cheddar: 1/4 cup reduced-fat shredded cheddar
    steps:
      - id: make_stuffing
        do: Make per the package
        with: [stuffing]
      - id: soup_mix
        do: Mix in a bowl
        with: [soup, milk]
      - id: base
        do: Spread in the dish; season
        with: [chicken, salt, pepper]
      - id: layer
        do: Layer on top
        with: [base, ham, swiss]
      - id: top
        do: Pour soup mix over; top with stuffing; sprinkle with cheddar
        with: [layer, soup_mix, make_stuffing, cheddar]
      - do: Cover with foil; bake 35–40 min, uncovering for the last 10
        with: [top]
```

---

Tags: chicken, pork, oven, stovetop, savory, warm
