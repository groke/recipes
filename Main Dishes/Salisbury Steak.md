# Salisbury Steak

Great with mashed potatoes

**Cuisine:** American · **Serves:** 12 · **Prep:** 1 hr · **Cook:** 30 min · **Total:** 1 hr

## Ingredients

### Steaks

- 3 lbs ground beef
- 1 cup bread crumbs
- 1/3 cup heavy cream
- 4 tsp dry mustard
- 1 tsp Better than Bouillon , beef flavor
- 1 tsp Worcestershire sauce
- 2 Tbsp Ketchup
- 1 tsp salt
- 1 tsp pepper
- 2 Tbsp olive oil
- 2 Tbsp butter

### Gravy

- 1 sweet onion quartered and thinly sliced
- 4 1/2 cups Beef broth
- 1 tsp Worcestershire sauce
- 2 Tbsp ketchup
- 4 Tbsp Cornstarch
- 1/2 tsp salt

## Directions

1. Steaks:
2. Combine, beef, breadcrumbs, cream, mustard, bouillon, Worcestershire, ketchup, salt and pepper in a bowl. Divide mixture into 12 oblong patties.
3. Heat olive oil and butter in a large skillet on medium-high heat. Fry the patties on both sides until nicely crusty and no longer pink in the middle, about 3 minutes per side. Remove the patties to a cookie sheet and keep warm in the oven on 200 degrees.
4. Add onions to the pan and saute for 4 minutes. Add ONLY 4 cups of beef broth, Worcestershire sauce, and ketchup. Cook 2-3 minutes to reduce slightly.
5. Make a slurry by mixing the cornstarch and remaining 1/2 cup beef broth. Add slurry to gravy. Stir and cook 3-4 minutes.
6. Return the steaks to the skillet and spoon the gravy over the top. Serve.
7. Great with mashed potatoes, peas and carrots, and broccoli and cheese.
8. *Do not freeze the gravy! The texture will be like applesauce and will not smooth out. Preparing the patties ahead of time is okay.

## Grid

```yaml
setup:
  - Heat oven to 200°F to keep the patties warm
notes:
  - Great with mashed potatoes, peas and carrots, and broccoli and cheese.
  - Do not freeze the gravy; it turns grainy like applesauce and won't smooth out. Making the patties ahead is fine.
parts:
  - title: Steaks
    id: steaks
    ingredients:
      - beef: 3 lbs ground beef
      - crumbs: 1 cup bread crumbs
      - cream: 1/3 cup heavy cream
      - mustard: 4 tsp dry mustard
      - bouillon: 1 tsp Better than Bouillon, beef
      - worcestershire: 1 tsp Worcestershire sauce
      - ketchup: 2 Tbsp ketchup
      - salt: 1 tsp salt
      - pepper: 1 tsp pepper
      - oil: 2 Tbsp olive oil
      - butter: 2 Tbsp butter
    steps:
      - id: mix
        do: Combine in a bowl
        with: [beef, crumbs, cream, mustard, bouillon, worcestershire, ketchup, salt, pepper]
      - id: shape
        do: Form 12 oblong patties
        with: [mix]
      - id: heat
        do: Heat in a large skillet, medium-high
        with: [oil, butter]
      - do: Fry about 3 min per side until crusty and no longer pink; keep warm in the oven
        with: [shape, heat]
  - title: Gravy
    ingredients:
      - onion: 1 sweet onion, quartered and thinly sliced
      - broth: 4 cups beef broth
      - worcestershire: 1 tsp Worcestershire sauce
      - ketchup: 2 Tbsp ketchup
      - salt: 1/2 tsp salt
      - cornstarch: 4 Tbsp cornstarch
      - broth_rest: Remaining 1/2 cup beef broth
    steps:
      - id: saute
        do: Sauté in the skillet 4 min
        with: [onion]
      - id: reduce
        do: Add; cook 2–3 min to reduce slightly
        with: [saute, broth, worcestershire, ketchup, salt]
      - id: slurry
        do: Mix into a slurry
        with: [cornstarch, broth_rest]
      - id: thicken
        do: Stir in; cook 3–4 min
        with: [reduce, slurry]
      - do: Return the steaks to the skillet; spoon gravy over
        with: [thicken, steaks]
```

---

Subcategory: Meat - Other
Tags: beef, stovetop, savory, warm, make-ahead
