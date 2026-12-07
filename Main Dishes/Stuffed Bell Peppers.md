# Stuffed Bell Peppers

Seasoned ground beef and rice baked in bell peppers

**Cuisine:** American · **Serves:** 8 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 10 large bell peppers
- 1 1/2 cups onion, diced
- 2 tsp garlic, minced
- 4 cups rice, cooked
- 2 lbs ground beef or ground chicken
- 1 3/4 cups or 14 oz can tomato sauce, divided in half
- 2 Tbsp fresh parsley, minced or 1 Tbsp dried parsley
- 2 tsp sea salt
- 1/2 tsp black pepper

## Directions

1. Cut off the very top of the bell peppers and discard the seeds to create little "bowls".
2. Bring 8 cups of water to a boil in a large pot. Blanch the bell peppers for 1 to 2 minutes, until tender-crisp. Drain the hot water from each pepper then plunge each completely into ice water to cool for 3 minutes. Remove each from the ice bath and set them in a casserole dish. Set aside.
3. In a large saute pan, cook ground beef and diced onions until the meat is barely cooked through or to 150 degrees, it will finish cooking in the oven. Crumble and stir the meat as it cooks. Drain the fat.
4. Add the garlic, half of the tomato sauce, parsley, and salt and pepper to the meat mixture, stir well. Add all the rice and stir again.
5. Preheat oven to 350 degrees.
6. Fill the pepper "bowls" with the meat and rice mixture. Spoon the remaining tomato sauce over the top of the stuffed peppers. Cover and bake until the peppers are tender, about 30 minutes.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
parts:
  - ingredients:
      - peppers: 10 large bell peppers
      - water: 8 cups water
      - ice: Ice water
      - beef: 2 lbs ground beef or ground chicken
      - onion: 1 1/2 cups onion, diced
      - garlic: 2 tsp garlic, minced
      - sauce: Half of the tomato sauce (1 3/4 cups / 14 oz can)
      - parsley: 2 Tbsp fresh parsley, minced, or 1 Tbsp dried
      - salt: 2 tsp sea salt
      - pepper: 1/2 tsp black pepper
      - rice: 4 cups cooked rice
      - rest_sauce: Rest of the tomato sauce
    steps:
      - id: cut
        do: Cut off tops; remove seeds
        with: [peppers]
      - id: blanch
        do: Blanch in boiling water 1–2 min until tender-crisp; drain; cool in ice water 3 min; set in a casserole dish
        with: [cut, water, ice]
      - id: brown
        do: Cook in a large sauté pan, crumbling, until barely done (150°F); drain fat
        with: [beef, onion]
      - id: season
        do: Stir in
        with: [brown, garlic, sauce, parsley, salt, pepper]
      - id: filling
        do: Stir in
        with: [season, rice]
      - do: Fill peppers; spoon sauce over; cover and bake about 30 min until peppers are tender
        with: [blanch, filling, rest_sauce]
```

---

Subcategory: Stuffed Peppers
Tags: beef, oven, stovetop, savory, warm
