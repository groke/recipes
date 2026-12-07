# Au Gratin Potatoes

![Au Gratin Potatoes](<Au Gratin Potatoes.jpg>)

Cheesy potatoes with onions

**Cuisine:** American · **Serves:** 12 · **Prep:** 20 min · **Cook:** 1 hr 10 min · **Total:** 1 hr 30 min

## Ingredients

- 2 lbs. (about 6 medium) potatoes sliced thinly
- 2 cups milk
- 1 medium onion chopped (about 1/2 cup)
- 1 1/2 cups shredded cheddar cheese
- 1/4 cup margarine or butter
- 1 Tbsp flour
- 1/2 cup shredded cheddar cheese
- 1 tsp salt
- 1/2 cup panko bread crumbs
- 1/4 tsp pepper
- Opt. French's fried onions

## Directions

1. Prepare potatoes; place in 1 ½ quart casserole dish or 9 x 13 pan. Saute onions in margarine in a saucepan until onions are tender. Stir in flour, salt and pepper. Cook over low heat until mixture is thick.
2. Add milk and 1 ½ cups cheese. Heat to boiling, stirring constantly. Pour cheese mixture over potatoes. Cover with foil.
3. Bake at 400 degrees for 40 minutes.
4. Mix ½ cup of cheese, all the panko bread crumbs, and optional fried onions if using. Sprinkle over top. Bake an additional 15 minutes or until top is brown and bubbly.

## Grid

```yaml
notes:
  - The original card said "1/2 panko" with no unit; 1/2 cup matches similar recipes.
setup:
  - Preheat oven to 400°F
parts:
  - ingredients:
      - potatoes: 2 lbs (about 6 medium) potatoes, thinly sliced
      - margarine: 1/4 cup margarine or butter
      - onion: 1 medium onion, chopped (about 1/2 cup)
      - flour: 1 Tbsp flour
      - salt: 1 tsp salt
      - pepper: 1/4 tsp pepper
      - milk: 2 cups milk
      - cheese: 1 1/2 cups shredded cheddar cheese
      - cheese_top: 1/2 cup shredded cheddar cheese
      - panko: 1/2 cup panko bread crumbs
      - fried_onions: French's fried onions (optional)
    steps:
      - id: dish
        do: Place in a 1 1/2 qt casserole or 9x13 pan
        with: [potatoes]
      - id: saute
        do: Sauté in a saucepan until tender
        with: [margarine, onion]
      - id: thicken
        do: Stir in; cook over low heat until thick
        with: [saute, flour, salt, pepper]
      - id: sauce
        do: Add; heat to boiling, stirring constantly
        with: [thicken, milk, cheese]
      - id: bake
        do: Pour over potatoes; cover with foil; bake 400°F 40 min
        with: [dish, sauce]
      - id: topping
        do: Mix
        with: [cheese_top, panko, fried_onions]
      - do: Sprinkle over top; bake 15 min more until brown and bubbly
        with: [bake, topping]
```

---

Subcategory: Potatoes
Tags: vegetarian, oven, stovetop, savory, warm
