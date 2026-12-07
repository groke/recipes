# Shish Kabobs

![Shish Kabobs](<Shish Kabobs.jpg>)

**Serves:** 4 · **Prep:** 20 min · **Cook:** 1 hr · **Total:** 1 hr 20 min

## Ingredients

- 2 pounds beef steak cubed in 1 inch square pieces, and marinated
- 12-15 bamboo or shish kabob sticks
- 1 red pepper cut into 1 inch or bigger cubes
- 1 green pepper cut into 1 inch or bigger cubes
- 1 zucchini cut in 1/2 inch rounds
- 1 onion cut into 1 inch or bigger pieces
- 1 yellow squash cut in 1/2 inch rounds
- 1 small can pineapple chunks
- 1 carrot sliced thin

### Marinade ingredients:

- cooking oil about 1 cup
- 1/2 tsp salt and pepper
- 1 cup Apple Cider vinegar
- 8 shakes soy sauce
- 3 Tbsp honey
- 1 tsp ground ginger
- 1 cup water
- 1 cup red cooking wine Optional
- granulated garlic enough to make meat feel gritty

## Directions

1. 24 hours before:
2. Cut beef steak into cubes. Whisk marinade ingredients together, add beef steak, cover with plastic wrap and allow to sit in refrigerator for up to 24 hours.
3. Soak bamboo sticks in water on cookie sheet for 10 minutes. Discard water. Thread kabob ingredients onto sticks, alternating about two vegetables for every piece of steak. Be sure to include at least one of each veggie on each kabob. Aline kabobs on cookie sheet in single layer. Broil for about 2 minutes on top and bottom sides, just long enough for steaks to begin to brown around edges. Lining the baking sheet with aluminum foil will make for easier clean up. Serve with buttered rice or pasta, or as an appetizer.

## Grid

```yaml
notes:
  - Lining the baking sheet with aluminum foil makes cleanup easier.
  - Serve with buttered rice or pasta, or as an appetizer.
parts:
  - title: Kabobs
    ingredients:
      - beef: 2 lbs beef steak, in 1-inch cubes
      - sticks: 12–15 bamboo or shish kabob sticks
      - red_pepper: 1 red pepper, in 1-inch or bigger cubes
      - green_pepper: 1 green pepper, in 1-inch or bigger cubes
      - zucchini: 1 zucchini, in 1/2-inch rounds
      - onion: 1 onion, in 1-inch or bigger pieces
      - squash: 1 yellow squash, in 1/2-inch rounds
      - pineapple: 1 small can pineapple chunks
      - carrot: 1 carrot, thinly sliced
    steps:
      - id: marinate
        do: Add; cover; refrigerate up to 24 hr
        with: [beef, marinade]
      - id: soak
        do: Soak in water on a cookie sheet 10 min; drain
        with: [sticks]
      - id: thread
        do: Thread about 2 veggies per piece of steak, at least one of each veggie per kabob
        with: [marinate, soak, red_pepper, green_pepper, zucchini, onion, squash, pineapple, carrot]
      - do: Lay in a single layer on a cookie sheet; broil about 2 min per side, until steak edges begin to brown
        with: [thread]
  - title: Marinade
    id: marinade
    ingredients:
      - oil: About 1 cup cooking oil
      - salt_pepper: 1/2 tsp salt and pepper
      - vinegar: 1 cup apple cider vinegar
      - soy: 8 shakes soy sauce
      - honey: 3 Tbsp honey
      - ginger: 1 tsp ground ginger
      - water: 1 cup water
      - wine: 1 cup red cooking wine (optional)
      - garlic: Granulated garlic, enough to make the meat feel gritty
    steps:
      - do: Whisk together
        with: [oil, salt_pepper, vinegar, soy, honey, ginger, water, wine, garlic]
```

---

Subcategory: Meat - Steaks and Chops
Tags: beef, oven, savory, warm, make-ahead
