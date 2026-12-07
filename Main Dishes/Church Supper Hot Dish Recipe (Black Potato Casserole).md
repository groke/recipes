# Church Supper Hot Dish Recipe (Black Potato Casserole)

![Church Supper Hot Dish Recipe (Black Potato Casserole)](<Church Supper Hot Dish Recipe (Black Potato Casserole).jpg>)

**Cuisine:** American · **Serves:** 8 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 1 hr

**Source:** <http://www.tasteofhome.com/recipes/church-supper-hot-dish>

## Ingredients

- 1 pound ground beef
- 2 cups potatoes sliced peeled
- 2 cups celery finely chopped
- 3/4 cup carrots finely chopped
- 1/4 cup green pepper finely chopped
- 1/4 cup onion finely chopped
- 2 tablespoons butter
- 1 cup water
- 2 10-3/4 oz can condensed cream of mushroom soup undiluted
- 1 5oz can chow mein noodles divided
- 1 cup cheddar cheese shredded

## Directions

1. Preheat oven to 350 degrees. In a large skillet, cook beef over medium heat until no longer pink; drain and set aside.
2. In same skillet, saute potatoes, celery, carrots, green pepper and onion in butter 5 minutes. Add water; cover and simmer 10 minutes or until vegetables are tender. Stir in soup and cooked ground beef until blended.
3. Sprinkle half of the chow mein noodles into a greased shallow 2-qt. baking dish. Spoon meat mixture over noodles. Cover and bake 20 minutes. Top with cheese and remaining noodles. Bake, uncovered, 10 minutes longer or until heated through.
4. Don't try to prep the potatoes too far ahead of time, especially overnight, - they turn black!!

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Grease a shallow 2-qt baking dish
notes:
  - Don't prep the potatoes too far ahead, especially overnight; they turn black.
parts:
  - ingredients:
      - beef: 1 lb ground beef
      - potatoes: 2 cups peeled, sliced potatoes
      - celery: 2 cups finely chopped celery
      - carrots: 3/4 cup finely chopped carrots
      - pepper: 1/4 cup finely chopped green pepper
      - onion: 1/4 cup finely chopped onion
      - butter: 2 Tbsp butter
      - water: 1 cup water
      - soup: 2 (10 3/4 oz) cans condensed cream of mushroom soup
      - noodles: Half of a 5 oz can chow mein noodles
      - cheese: 1 cup shredded cheddar
      - noodles_rest: Rest of the chow mein noodles
    steps:
      - id: brown
        do: Cook in a large skillet over medium heat until no longer pink; drain
        with: [beef]
      - id: saute
        do: Sauté in the same skillet 5 min
        with: [potatoes, celery, carrots, pepper, onion, butter]
      - id: simmer
        do: Add; cover, simmer 10 min until tender
        with: [saute, water]
      - id: filling
        do: Stir in until blended
        with: [simmer, soup, brown]
      - id: layer
        do: Sprinkle noodles in the dish; spoon filling over; cover, bake 20 min
        with: [noodles, filling]
      - do: Top; bake uncovered 10 min until heated through
        with: [layer, cheese, noodles_rest]
```

---

Subcategory: Casseroles
Tags: beef, oven, stovetop, savory, warm
