# Shepherd's Pie

**Cuisine:** American · **Serves:** 6 · **Prep:** 20 min · **Cook:** 25 min · **Total:** 45 min

## Ingredients

- 1 lb ground beef
- 1/2 cup onions diced
- 2 tsp garlic minced
- 3 Tbsp flour
- 1 Tbsp tomato paste
- 1 Tbsp Worcestershire sauce
- 1 Tbsp soy sauce OR coconut aminos
- 1 14.5 oz can beef bone broth
- 2 cups frozen mixed vegetables (corn, carrot, peas, beans)
- 1 tsp salt
- 1 13.75 oz box of instant mashed potatoes (or 5 cups prepared mashed potatoes)
- 1 cup shredded cheddar cheese

## Directions

1. In a large skillet, saute ground beef, onion and garlic until ground beef is cooked thoroughly.
2. Add flour to the meat mixture.
3. Add tomato paste, Worcestershire sauce, soy sauce, beef broth, and salt. Cook for five minutes or until sauce begins to thicken.
4. Preheat oven to 400 degrees.
5. Add frozen vegetables to meat mixture. Pour meat mixture into 9x13 baking dish.
6. Carefully spread mashed potatoes over meat mixture. Top with cheese.
7. Bake for 20 minutes or until cheese is melted and the meat mixture is bubbly.

## Grid

```yaml
setup:
  - Preheat oven to 400°F
parts:
  - ingredients:
      - beef: 1 lb ground beef
      - onions: 1/2 cup diced onions
      - garlic: 2 tsp minced garlic
      - flour: 3 Tbsp flour
      - tomato_paste: 1 Tbsp tomato paste
      - worcestershire: 1 Tbsp Worcestershire sauce
      - soy: 1 Tbsp soy sauce or coconut aminos
      - broth: 1 (14.5 oz) can beef bone broth
      - salt: 1 tsp salt
      - vegetables: 2 cups frozen mixed vegetables
      - potatoes: 1 (13.75 oz) box instant mashed potatoes, prepared (or 5 cups mashed potatoes)
      - cheese: 1 cup shredded cheddar
    steps:
      - id: brown
        do: Sauté in a large skillet until the beef is cooked through
        with: [beef, onions, garlic]
      - id: thicken
        do: Stir in
        with: [brown, flour]
      - id: sauce
        do: Add; cook 5 min until the sauce starts to thicken
        with: [thicken, tomato_paste, worcestershire, soy, broth, salt]
      - id: veg
        do: Stir in; pour into a 9x13 dish
        with: [sauce, vegetables]
      - do: Spread potatoes over; top with cheese; bake 20 min until cheese melts and filling bubbles
        with: [veg, potatoes, cheese]
```

---

Subcategory: Casseroles
Tags: beef, oven, stovetop, savory, warm
