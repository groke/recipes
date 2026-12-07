# Mexican Rice

![Mexican Rice](<Mexican Rice.jpg>)

Adapted from rice cooker method

**Cuisine:** Mexican · **Serves:** 8 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://comfortfoodinfusion.com/rice-cooker-mexican-rice/>

## Ingredients

- 2 cup* rice (white long grain)
- 4 cups vegetable or chicken broth
- 6 oz tomato paste
- 2 Tbsp. butter or margarine
- 2 Tbsp olive oil
- 1 cup onion diced
- 1/2 cup green bell pepper diced
- 3 tsp minced garlic
- 4 oz canned diced green chiles (mild) optional
- pepper (to taste)
- pinch of red pepper flakes (or more to taste)

## Directions

1. Place all ingredients into a medium pot.
2. Give it a good stir.
3. Turn the heat on medium high.
4. When the liquid comes to a full boil, turn the heat down to medium low and cover with a tight fitting lid. Allow to cook 15 minutes.
5. Check to see if the rice is done by cutting into the middle with a utensil and slightly pushing the rice to one side just enough to see to the bottom of the pot. It is done cooking when no more water remains at the bottom.
6. When finished cooking, let rice sit for 5 more minutes with the lid on. Fluff with a fork and serve!

## Grid

```yaml
notes:
  - To check doneness, push the rice aside in the middle to see the bottom of the pot; it's done when no water remains.
parts:
  - ingredients:
      - rice: 2 cups long-grain white rice
      - broth: 4 cups vegetable or chicken broth
      - paste: 6 oz tomato paste
      - butter: 2 Tbsp butter or margarine
      - oil: 2 Tbsp olive oil
      - onion: 1 cup onion, diced
      - bell_pepper: 1/2 cup green bell pepper, diced
      - garlic: 3 tsp minced garlic
      - chiles: 4 oz canned diced mild green chiles (optional)
      - pepper: Pepper to taste
      - flakes: Pinch of red pepper flakes (or more to taste)
    steps:
      - id: combine
        do: Stir well in a medium pot
        with: [rice, broth, paste, butter, oil, onion, bell_pepper, garlic, chiles, pepper, flakes]
      - id: boil
        do: Bring to a full boil over medium-high
        with: [combine]
      - id: simmer
        do: Cover tightly; cook on medium-low 15 min, until no water remains
        with: [boil]
      - do: Rest 5 min covered; fluff with a fork
        with: [simmer]
```

---

Subcategory: Rice
Tags: vegetarian, stovetop, quick, savory, warm
