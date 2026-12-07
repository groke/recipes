# Potato Cream Soup

![Potato Cream Soup](<Potato Cream Soup.jpg>)

adapted from guest chef Lindsey Sorgard, at TammysRecipes.com

**Cuisine:** American · **Serves:** 8 · **Prep:** 40 min · **Cook:** 1 hr · **Total:** 1 hr 40 min

## Ingredients

- 5 cups chicken broth
- 1/2 cup flour
- 2 cups chopped onion
- 1 tsp salt
- 10 cups sliced and peeled potatoes
- pepper to taste
- 3 potatoes, scrubbed left whole
- 4 cups milk
- 1/2 cup butter (one stick) melted
- 1/2 lb bacon or ham diced and cooked

## Directions

1. Bring broth, onion, and potatoes to a boil. Reduce heat and simmer 10 minutes or until done. Blend until smooth with an immersion or hand blender. Set aside.
2. Place the three whole potatoes in microwave and cook until a fork can be poked into them easily (same as a baked potato). Remove from microwave with hot pads, allow to cool to handle. Discard peel, chop potatoes into bite size chunks. Set aside.
3. In a large sauce pan, stir together the butter, flour, salt & pepper to make a roux. Add milk all at once. Cook and stir over medium heat until thick and bubbly. Stir into potato mixture. Add reserved potato chunks.
4. Serve topped with bacon bits. Goes great with bread sticks or biscuits.

## Grid

```yaml
notes:
  - Goes great with bread sticks or biscuits.
parts:
  - ingredients:
      - broth: 5 cups chicken broth
      - onion: 2 cups chopped onion
      - sliced: 10 cups sliced, peeled potatoes
      - whole: 3 potatoes, scrubbed, left whole
      - butter: 1/2 cup butter, melted
      - flour: 1/2 cup flour
      - salt: 1 tsp salt
      - pepper: Pepper to taste
      - milk: 4 cups milk
      - bacon: 1/2 lb bacon or ham, diced and cooked
    steps:
      - id: base
        do: Boil; simmer 10 min until done; blend smooth
        with: [broth, onion, sliced]
      - id: chunks
        do: Microwave until fork-tender; cool; peel; cut into bite-size chunks
        with: [whole]
      - id: roux
        do: Stir together in a large saucepan
        with: [butter, flour, salt, pepper]
      - id: thicken
        do: Add all at once; cook and stir over medium heat until thick and bubbly
        with: [roux, milk]
      - id: combine
        do: Stir into potato mixture; add potato chunks
        with: [thicken, base, chunks]
      - do: Serve topped with bacon
        with: [combine, bacon]
```

---

Subcategory: Cream-style Soups
Tags: pork, stovetop, savory, warm
