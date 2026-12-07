# Meg's Lasagna

![Meg's Lasagna](<Meg's Lasagna.jpg>)

**Serves:** 12 · **Prep:** 20 min · **Cook:** 40 min · **Total:** 1 hr

## Ingredients

- 1 Medium Onion diced
- 2 lbs Ground beef
- 10 cups Mozzarella grated
- 1 8 oz pkg Oven Ready Lasagna Noodles

### Sauce

- 2 24 ounce Jars Spaghetti Sauce (not Hunt's) 1 meat flavored, 1 garlic and onion flavored
- 1 15 oz can Tomato sauce
- 10 cloves Garlic minced
- 2 tsp Herbs de Provence
- 2 tsp Marjoram
- 1 tsp Basil
- 1 tsp beef flavored Better than Bullion

## Directions

1. Saute onions for several minutes in large pot.
2. Add the ground beef and cook until browned.
3. Add all the sauce ingredients and simmer.
4. Preheat oven to 400 degrees
5. Ladle a very thin layer of sauce into a 9x13 baking pan
6. Add a thin layer of noodles
7. Add a layer of sauce
8. Add a layer of cheese
9. Repeat noodles, sauce, cheese, noodles, sauce, cheese
10. Cover with aluminum foil and bake 35 minutes
11. Remove foil and bake another 5-10 minutes.
12. Let stand 5 minutes before cutting.

## Grid

```yaml
setup:
  - Preheat oven to 400°F
parts:
  - ingredients:
      - onion: 1 medium onion, diced
      - beef: 2 lbs ground beef
      - jars: 2 jars (24 oz) spaghetti sauce (not Hunt's), 1 meat, 1 garlic and onion
      - tomato_sauce: 1 can (15 oz) tomato sauce
      - garlic: 10 cloves garlic, minced
      - herbs: 2 tsp herbes de Provence
      - marjoram: 2 tsp marjoram
      - basil: 1 tsp basil
      - bouillon: 1 tsp beef Better Than Bouillon
      - noodles: 1 pkg (8 oz) oven-ready lasagna noodles
      - mozzarella: 10 cups mozzarella, grated
    steps:
      - id: saute
        do: Sauté several minutes in a large pot
        with: [onion]
      - id: brown
        do: Add; cook until browned
        with: [saute, beef]
      - id: sauce
        do: Add; simmer
        with: [brown, jars, tomato_sauce, garlic, herbs, marjoram, basil, bouillon]
      - id: layer
        do: Ladle a thin layer of sauce into a 9x13 pan; layer noodles, sauce, cheese 3 times
        with: [sauce, noodles, mozzarella]
      - do: Cover with foil; bake 400°F 35 min; uncover, bake 5–10 min more; stand 5 min before cutting
        with: [layer]
```

---

Subcategory: Pasta
Tags: beef, oven, stovetop, savory, warm
