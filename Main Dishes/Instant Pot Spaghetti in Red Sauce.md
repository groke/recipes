# Instant Pot Spaghetti in Red Sauce

Easy dinner for a crowd or meal batching; freezes well.

**Cuisine:** Italian · **Serves:** 12 · **Prep:** 20 min · **Cook:** 25 min · **Total:** 45 min

## Ingredients

- 4 Tbsp olive oil
- 1/2 cup sweet onion, diced
- 2 Tbsp garlic, minced
- 1 to 2 lbs ground beef
- 2 tsp salt
- 4 cups water
- 16 oz dry thin spaghetti noodles
- 1 24 oz jar onion and garlic spaghetti sauce
- 1 24 oz jar meat flavored spaghetti sauce
- 1 tsp dried basil
- 1 tsp dried marjoram

## Directions

1. Using the saute function on medium heat, allow the pot to get hot. Then add oil and onions, saute for 3 minutes.
2. Stir in garlic, ground beef, and salt then cook the beef to 120 degrees or until most of the pink is gone.
3. Press Cancel button, then Manual button. Add the water then scrape the bottom of the pot to remove burnt bits.
4. Add the dried herbs. Break the spaghetti into thirds and lay it all on top.
5. Pour sauces and water over the spaghetti then . Using a pair of tongs fold the pasta into the sauce. Be sure all the spaghetti is covered by the sauce.
6. Secure the lid, turn the knob to Sealing position, set for 5 minutes.
7. Natural release for 5 minutes then quick release. Stir and serve with garlic bread and salad.

## Grid

```yaml
notes:
  - Serve with garlic bread and salad.
parts:
  - ingredients:
      - oil: 4 Tbsp olive oil
      - onion: 1/2 cup sweet onion, diced
      - garlic: 2 Tbsp garlic, minced
      - beef: 1 to 2 lbs ground beef
      - salt: 2 tsp salt
      - water: 4 cups water
      - basil: 1 tsp dried basil
      - marjoram: 1 tsp dried marjoram
      - spaghetti: 16 oz dry thin spaghetti
      - sauce_garlic: 1 (24 oz) jar onion and garlic spaghetti sauce
      - sauce_meat: 1 (24 oz) jar meat-flavored spaghetti sauce
    steps:
      - id: saute
        do: Heat pot on Sauté (medium); add; sauté 3 min
        with: [oil, onion]
      - id: brown
        do: Stir in; cook until most of the pink is gone (120°F)
        with: [saute, garlic, beef, salt]
      - id: deglaze
        do: Press Cancel, then Manual; add water; scrape the bottom clean
        with: [brown, water]
      - id: layer
        do: Add herbs; break spaghetti in thirds and lay on top; pour sauces over; fold in with tongs until all is covered
        with: [deglaze, basil, marjoram, spaghetti, sauce_garlic, sauce_meat]
      - do: Seal; cook 5 min; natural release 5 min, then quick release; stir
        with: [layer]
```

---

Subcategory: Pasta
Tags: beef, instant-pot, savory, warm, make-ahead
