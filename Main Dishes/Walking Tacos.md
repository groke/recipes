# Walking Tacos

![Walking Tacos](<Walking Tacos.jpg>)

Great for camping and at home.

**Serves:** 12 · **Prep:** 20 min · **Cook:** 5 min · **Total:** 25 min

## Ingredients

- 1 Tbsp olive oil
- 2 cups onion chopped
- 2 Tbsp anaheim pepper seeds removed, diced
- 2 lb ground beef
- 2 packets taco seasoning
- 28 oz tomato sauce
- 2 14oz can kidney beans rinsed
- 1 14oz can black beans rinsed
- 2 14oz can diced tomatoes
- 12 individual bags Fritos chili cheese chips
- lettuce shredded
- tomatoes diced
- sour cream
- Mexican cheese blend shredded

## Directions

1. Heat oil in a skillet or small soup pot. Saute onions in oil over medium heat until they soften. Add jalapenos and saute an additional 2-3 minutes.
2. Add ground beef to the pot and cook until the meat is no longer pink. Drain the excess fat.
3. Add the taco seasoning, tomato sauce, kidney and black beans, and diced tomatoes and cook, stirring occasionally, until heated through.
4. To assemble, open Fritos bags and fill with meat mixture to about 2/3 full. Add toppings as desired and enjoy!

## Grid

```yaml
parts:
  - ingredients:
      - oil: 1 Tbsp olive oil
      - onion: 2 cups onion, chopped
      - pepper: 2 Tbsp Anaheim pepper, seeded and diced
      - beef: 2 lbs ground beef
      - seasoning: 2 packets taco seasoning
      - tomato_sauce: 28 oz tomato sauce
      - kidney: 2 cans (14 oz) kidney beans, rinsed
      - black: 1 can (14 oz) black beans, rinsed
      - diced_tomatoes: 2 cans (14 oz) diced tomatoes
      - fritos: 12 individual bags Fritos chili cheese chips
      - lettuce: Lettuce, shredded
      - tomatoes: Tomatoes, diced
      - sour_cream: Sour cream
      - cheese: Mexican cheese blend, shredded
    steps:
      - id: saute
        do: Heat oil in a skillet or pot; sauté onions over medium heat until soft
        with: [oil, onion]
      - id: pepper_cooked
        do: Add; sauté 2–3 min more
        with: [saute, pepper]
      - id: brown
        do: Add; cook until no longer pink; drain fat
        with: [pepper_cooked, beef]
      - id: simmer
        do: Add; cook, stirring now and then, until heated through
        with: [brown, seasoning, tomato_sauce, kidney, black, diced_tomatoes]
      - do: Open bags; fill 2/3 full with meat mixture; add toppings
        with: [simmer, fritos, lettuce, tomatoes, sour_cream, cheese]
```

---

Subcategory: Tacos, Burritos and Enchiladas
Tags: beef, stovetop, quick, savory, warm
