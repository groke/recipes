# Mashed Potatoes

basic mashed potatoes for any occasion

**Cuisine:** American · **Serves:** 8 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 2 lbs Russet potatoes
- 3/4 cup milk
- 1/4 cup or 4 Tbsps butter
- 1 tsp Real salt
- 1 tsp table salt
- 1/2 tsp pepper (optional)

## Directions

1. Peel the potatoes until all the brown spots are removed. Rinse the potatoes.
2. Set 12 cups of water on the stovetop at highest heat in a large pot with a lid. Add Real salt to the water.
3. While the water is heating up, cut the potatoes into same-size chunks, about one inch.
4. When the water is boiling, add the potatoes using a long handled utensil or a cutting board to keep the boiling water from splashing back at you. Turn the heat down to medium high. Place the lid askew so the steam may vent. Cook for 15 minutes or until the potatoes are fork tender.
5. Set a large colander in the sink. Carefully drain the potatoes into the colander.
6. Move the drained potatoes to a large mixing bowl. Add butter, milk, pepper and table salt to the bowl. Using a handheld potato masher or an electric beater, mash the potatoes until there are no lumps. If the mixture is dry, add a couple tablespoons of milk at a time until the consistency is pleasing.
7. Serve right away or keep warm in a slow cooker.

## Grid

```yaml
notes:
  - Add the potatoes with a long-handled utensil or a cutting board so the boiling water doesn't splash back at you.
  - Serve right away or keep warm in a slow cooker.
parts:
  - ingredients:
      - potatoes: 2 lbs Russet potatoes
      - water: 12 cups water
      - real_salt: 1 tsp Real salt
      - butter: 1/4 cup (4 Tbsp) butter
      - milk: 3/4 cup milk
      - pepper: 1/2 tsp pepper (optional)
      - table_salt: 1 tsp table salt
    steps:
      - id: prep
        do: Peel off all brown spots; rinse; cut into same-size 1-inch chunks
        with: [potatoes]
      - id: boil
        do: Bring to a boil in a large lidded pot on highest heat
        with: [water, real_salt]
      - id: cook
        do: Add potatoes; cook on medium-high, lid askew, 15 min until fork tender
        with: [prep, boil]
      - id: drain
        do: Drain in a colander; move to a large bowl
        with: [cook]
      - do: Add; mash until no lumps (if dry, add milk a couple Tbsp at a time)
        with: [drain, butter, milk, pepper, table_salt]
```

---

Subcategory: Potatoes
Tags: vegetarian, stovetop, savory, warm
