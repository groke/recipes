# Mediterranean Kale, Cannellini and Farro Stew

![Mediterranean Kale, Cannellini and Farro Stew](<Mediterranean Kale, Cannellini and Farro Stew.jpg>)

**Serves:** 6 · **Prep:** 15 min · **Cook:** 15 min · **Total:** 30 min

**Source:** <http://www.cookingclassy.com/mediterranean-kale-cannellini-farro-stew/>

## Ingredients

- 2 Tbsp olive oil
- 1 cup carrots diced (about 2 medium)
- 1 cup chopped yellow onion (1 small)
- 1 cup chopped celery (about 2)
- 4 cloves garlic minced
- 5 cups low-sodium vegetable broth
- 1 (14.5 oz) can diced tomatoes
- 1 cup farro rinsed
- 1 tsp dried oregano
- 1 bay leaf
- Salt to taste
- 1/2 cup slightly packed parsley sprigs (stems included)
- 4 cups slightly packed chopped kale thick ribs removed
- 1 (15 oz) can cannellini beans drained and rinsed
- 1 Tbsp fresh lemon juice
- Feta cheese crumbled, for serving

## Directions

1. Heat oil in a large pot over medium-high heat. Add carrots, onion and celery and saute 3 minutes. Add garlic and saute 30 seconds longer. Stir in vegetable broth, tomatoes, farro, oregano, bay leaf and season with salt to taste. Lay parsley in a mound on top of soup and bring soup to a boil. Reduce heat just below medium. Cover and cook 20 minutes, then remove parsley, stir in kale and cook 10 - 15 minutes longer, adding in cannellini beans during last few minutes of cooking, until both farro and kale are tender.Remove bay leaf, stir in lemon juice and add additional vegetable broth or some water to thin soup as desired (the farro will absorb more liquid as the soup rests). Serve warm topping each serving with feta cheese.Recipe source: adapted from BHG

## Grid

```yaml
notes:
  - The farro absorbs more liquid as the soup rests.
  - Adapted from BHG.
parts:
  - ingredients:
      - oil: 2 Tbsp olive oil
      - carrots: 1 cup diced carrots (about 2 medium)
      - onion: 1 cup chopped yellow onion (1 small)
      - celery: 1 cup chopped celery (about 2)
      - garlic: 4 cloves garlic, minced
      - broth: 5 cups low-sodium vegetable broth
      - tomatoes: 1 (14.5 oz) can diced tomatoes
      - farro: 1 cup farro, rinsed
      - oregano: 1 tsp dried oregano
      - bay: 1 bay leaf
      - salt: Salt to taste
      - parsley: 1/2 cup parsley sprigs, slightly packed (stems included)
      - kale: 4 cups chopped kale, slightly packed, thick ribs removed
      - beans: 1 (15 oz) can cannellini beans, drained and rinsed
      - lemon: 1 Tbsp fresh lemon juice
      - thin: Extra vegetable broth or water, to thin (optional)
      - feta: Crumbled feta cheese, for serving
    steps:
      - id: saute
        do: Heat oil in a large pot, medium-high; sauté 3 min
        with: [oil, carrots, onion, celery]
      - id: garlic_in
        do: Sauté 30 sec more
        with: [saute, garlic]
      - id: boil
        do: Stir in; lay parsley in a mound on top; bring to a boil
        with: [garlic_in, broth, tomatoes, farro, oregano, bay, salt, parsley]
      - id: simmer
        do: Reduce heat to just below medium; cover, cook 20 min; remove parsley; stir in kale, cook 10–15 min, adding beans the last few min, until farro and kale are tender
        with: [boil, kale, beans]
      - do: Remove bay leaf; stir in lemon juice; thin as you like; top each serving with feta
        with: [simmer, lemon, thin, feta]
```

---

Tags: vegetarian, stovetop, savory, warm
