# Taco Seasoning

use with 10 lbs ground meat

**Cuisine:** Mexican · **Serves:** 1 · **Prep:** 10 min · **Cook:** 30 min · **Total:** 10 min

## Ingredients

- 1/2 cup chili powder
- 1/8 cup oregano
- 1/4 cup garlic powder
- 1/4 cup salt
- 1/4 cup cumin
- 1/4 cup potato starch
- 1/2 cup onion powder

## Directions

1. Add ingredients to 10 lbs. cooked ground beef or chicken and add 2 to 2.5 cups of water. Stir thoroughly over low heat. Serve.

## Grid

```yaml
parts:
  - ingredients:
      - chili: 1/2 cup chili powder
      - oregano: 1/8 cup oregano
      - garlic: 1/4 cup garlic powder
      - salt: 1/4 cup salt
      - cumin: 1/4 cup cumin
      - starch: 1/4 cup potato starch
      - onion: 1/2 cup onion powder
      - meat: 10 lbs cooked ground beef or chicken
      - water: 2 to 2 1/2 cups water
    steps:
      - id: mix
        do: Mix
        with: [chili, oregano, garlic, salt, cumin, starch, onion]
      - do: Add to the meat with the water; stir thoroughly over low heat
        with: [mix, meat, water]
```

---

Subcategory: Other - Misc
Tags: vegetarian, no-cook, quick, savory
