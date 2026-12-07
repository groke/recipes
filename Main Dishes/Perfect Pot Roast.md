# Perfect Pot Roast

![Perfect Pot Roast](<Perfect Pot Roast.jpg>)

Feed your family with Ree Drummond's Perfect Pot Roast recipe from Food Network. Fresh rosemary and thyme add rich, herbal resonance to this hearty roast.

**Serves:** 6 · **Prep:** 30 min · **Cook:** 1 hr 30 min · **Total:** 2 hr

**Source:** <http://www.foodnetwork.com/recipes/ree-drummond/perfect-pot-roast-recipe>

## Ingredients

- Salt and freshly ground black pepper
- One 3- to 5-pound chuck roast
- 2 tablespoons olive oil
- 2 whole onions peeled and halved
- 6 whole carrots, unpeeled, cut into 2-inch pieces
- 1 cup red wine optional
- 3 cups beef broth
- 2-3 sprigs fresh rosemary
- 2-3 sprigs fresh thyme

## Directions

1. Preheat the oven to 275 degrees F.
2. Generously salt and pepper the chuck roast.
3. Heat the olive oil in large pot or Dutch oven over medium-high heat. Add the halved onions to the pot, browning them on both sides. Remove the onions to a plate.
4. Throw the carrots into the same very hot pot and toss them around a bit until slightly browned, about a minute or so. Reserve the carrots with the onions.
5. If needed, add a bit more olive oil to the very hot pot. Place the meat in the pot and sear it for about a minute on all sides until it is nice and brown all over. Remove the roast to a plate.
6. With the burner still on high, use either red wine or beef broth (about 1 cup) to deglaze the pot, scraping the bottom with a whisk. Place the roast back into the pot and add enough beef stock to cover the meat halfway.
7. Add in the onions and the carrots, along with the fresh herbs.
8. Put the lid on, then roast for 3 hours for a 3-pound roast. For a 4 to 5-pound roast, plan on 4 hours. The roast is ready when it's fall-apart tender.

## Grid

```yaml
setup:
  - Preheat oven to 275°F
parts:
  - ingredients:
      - oil: 2 Tbsp olive oil
      - onions: 2 whole onions, peeled and halved
      - carrots: 6 whole carrots, unpeeled, in 2-inch pieces
      - roast: One 3- to 5-lb chuck roast
      - salt_pepper: Salt and freshly ground black pepper
      - wine: 1 cup red wine (optional; or 1 cup of the broth)
      - broth: 3 cups beef broth
      - rosemary: 2–3 sprigs fresh rosemary
      - thyme: 2–3 sprigs fresh thyme
    steps:
      - id: brown_onions
        do: Brown both sides in hot oil in a Dutch oven over medium-high; remove
        with: [oil, onions]
      - id: brown_carrots
        do: Toss in the same hot pot about 1 min until slightly browned; remove
        with: [carrots]
      - id: season
        do: Season generously
        with: [roast, salt_pepper]
      - id: sear
        do: Sear about 1 min per side until brown all over (add oil if needed); remove
        with: [season]
      - id: deglaze
        do: Deglaze the pot over high heat, scraping with a whisk
        with: [wine]
      - id: liquid
        do: Return roast; add broth to cover it halfway
        with: [sear, deglaze, broth]
      - do: Add with the herbs; cover; roast 3 hr for 3 lb, 4 hr for 4–5 lb, until fall-apart tender
        with: [brown_onions, brown_carrots, liquid, rosemary, thyme]
```

---

Subcategory: Roasts
Tags: beef, oven, stovetop, savory, warm
