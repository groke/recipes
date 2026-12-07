# Hawaiian Haystacks

![Hawaiian Haystacks](<Hawaiian Haystacks.jpg>)

**Cuisine:** Hawaiian · **Serves:** 8 · **Prep:** 20 min · **Cook:** 30 min · **Total:** 20 min

## Ingredients

- 3 packets chicken gravy mix
- 3 cups water
- 1 lb. Chicken breast
- 1 tsp salt
- 1 tsp garlic powder
- 1 Tbsp olive oil
- 3 ribs celery diced
- 1 green pepper diced
- 1 cup peas warmed
- 3 carrots diced
- 1 cup pineapple chunks
- 1 tomato diced
- 2 cups chow mein noodles
- 1 cup almonds or peanuts slivered
- 1 cup shredded cheddar cheese
- 2 cups rice
- 4 cups water
- 1 tsp salt

## Directions

1. Prep all the raw veggies. Set aside dish of peas to be heated in microwave four minutes before serving the meal.
2. In a medium pot, combine rice with 4 cups water and 1 tsp salt. Heat to boiling then turn heat down to medium. Cook for 10 minutes or until all the water has been absorbed by the rice. Check this by cutting into the middle of the rice and pushing it gently to one side to see if any liquid remains. Do not stir until rice is finished cooking.
3. Season chicken with garlic powder and salt. Saute chicken in olive oil until cooked to 160 degrees. Allow to rest for 10 minutes before dicing.
4. Cook gravy mix according to instructions on the packet. Warm peas. Add diced chicken to gravy. Serve gravy over rice, top with veggies, cheese, and chow mein noodles. Canned chicken or turkey can be substituted for the chicken breast. If using turkey meat, use turkey gravy mix.

## Grid

```yaml
notes:
  - Canned chicken or turkey can replace the chicken breast. If using turkey, use turkey gravy mix.
parts:
  - title: Rice
    id: rice
    ingredients:
      - raw_rice: 2 cups rice
      - water: 4 cups water
      - salt: 1 tsp salt
    steps:
      - do: Bring to a boil in a medium pot; turn to medium; cook 10 min until water is absorbed (don't stir)
        with: [raw_rice, water, salt]
  - title: Chicken gravy
    id: gravy
    ingredients:
      - chicken: 1 lb chicken breast
      - garlic: 1 tsp garlic powder
      - salt: 1 tsp salt
      - oil: 1 Tbsp olive oil
      - gravy_mix: 3 packets chicken gravy mix
      - water: 3 cups water
    steps:
      - id: season
        do: Season
        with: [chicken, garlic, salt]
      - id: saute
        do: Sauté in oil to 160°F; rest 10 min; dice
        with: [season, oil]
      - id: gravy_cook
        do: Cook per packet directions
        with: [gravy_mix, water]
      - do: Add chicken to gravy
        with: [gravy_cook, saute]
  - title: Haystacks
    ingredients:
      - peas: 1 cup peas
      - celery: 3 ribs celery, diced
      - pepper: 1 green pepper, diced
      - carrots: 3 carrots, diced
      - pineapple: 1 cup pineapple chunks
      - tomato: 1 tomato, diced
      - cheese: 1 cup shredded cheddar cheese
      - noodles: 2 cups chow mein noodles
      - nuts: 1 cup slivered almonds or peanuts
    steps:
      - id: warm
        do: Microwave 4 min just before serving
        with: [peas]
      - do: Serve gravy over rice; top with veggies, cheese and noodles
        with: [rice, gravy, warm, celery, pepper, carrots, pineapple, tomato, cheese, noodles, nuts]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, savory, warm
