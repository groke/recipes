# Crushed Potatoes & Salmon

![Crushed Potatoes & Salmon](<Crushed Potatoes & Salmon.jpg>)

**Serves:** 20 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://www.foodnetwork.com/recipes/tyler-florence/smoked-trout-vodka-creme-fraiche-and-crispy-potatoes-recipe>

## Ingredients

- 1 1/2 pounds baby creamer potatoes in assorted colors (or fingerling potatoes)
- Extra-virgin olive oil
- Kosher salt
- Canola oil for frying
- 1/2 cup Creme Fraiche or sour cream
- 2 tablespoons vodka (opt)
- 8 ounces Smoked salmon bones removed
- 1 shallot thinly sliced
- 1/2 cup all-purpose flour or corn starch for gluten free
- Olive oil for shallow frying
- Radish sprouts
- Chopped fresh chives
- Fleur de sel
- Extra-virgin olive oil for drizzling

## Directions

1. Cook the potatoes: Preheat the oven to 350 degrees F. Place the potatoes in a roasting pan and drizzle with olive oil. Season with kosher salt and stir to evenly coat the potatoes. Roast for 30 to 35 minutes, until the potatoes are soft. Remove from the oven and allow to cool slightly. While the potatoes are still warm, gently press down on each one with the back of a pan or the side of a knife so it flattens to about 3/4 inch but stays intact (it's okay if the edges crack a bit, as they will get extra crisp when fried). Heat as much as a half inch of oil in a deep frying pan over medium heat. Once the oil reaches 350 degrees F, fry the crushed potatoes, in batches, for 5 to 6 minutes, until they become golden and crunchy. Drain on paper towels and season with salt.
2. If using sour cream and omitting the vodka, skip the next step. Make the vodka creme fraiche: Combine the creme fraiche and vodka in a mixing bowl and whisk vigorously to whip and combine. Season lightly with salt. Refrigerate until ready to use.
3. Prepare the toppings: Carefully flake the salmon fillets into small bite-size pieces. Fry the shallots: Separate the shallot slices into rings. Lightly dredge the rings in the flour. In a saute pan, heat 1/2 inch of olive oil to 350 degrees F. Fry the shallots for 2 to 3 minutes, until golden brown. Drain on paper towels and immediately season with kosher salt.
4. To assemble, place a small dollop of vodka creme fraiche or sour cream on each piece of potato and top it with a piece of salmon. Garnish with the radish sprouts, chives and fried shallots. Season with fleur de sel and drizzle with a little extra-virgin olive oil. Cover and refrigerate if not serving immediately. Serve within two hours of finishing.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
notes:
  - If using sour cream and no vodka, skip the vodka crème fraîche part.
  - It's okay if the potato edges crack when pressed; they get extra crisp when fried.
  - Cover and refrigerate if not serving right away. Serve within two hours.
parts:
  - title: Crushed potatoes
    id: potatoes
    ingredients:
      - baby_potatoes: 1 1/2 lbs baby creamer or fingerling potatoes
      - evoo: Extra-virgin olive oil
      - salt: Kosher salt
      - canola: Canola oil for frying
      - salt_after: Kosher salt
    steps:
      - id: roast
        do: Toss in a roasting pan; roast 30–35 min until soft; cool slightly
        with: [baby_potatoes, evoo, salt]
      - id: press
        do: While warm, press each to about 3/4 inch thick, keeping it intact
        with: [roast]
      - id: fry
        do: Fry in batches in 1/2 inch oil at 350°F, 5–6 min, until golden and crunchy; drain
        with: [press, canola]
      - do: Season
        with: [fry, salt_after]
  - title: Vodka crème fraîche
    id: creme
    ingredients:
      - creme_fraiche: 1/2 cup crème fraîche or sour cream
      - vodka: 2 Tbsp vodka (optional)
      - salt: Kosher salt
    steps:
      - do: Whisk vigorously; season lightly; refrigerate until needed
        with: [creme_fraiche, vodka, salt]
  - title: Fried shallots
    id: shallots
    ingredients:
      - shallot: 1 shallot, thinly sliced
      - flour: 1/2 cup flour (or cornstarch for gluten-free)
      - oil: Olive oil for shallow frying
      - salt: Kosher salt
    steps:
      - id: rings
        do: Separate into rings
        with: [shallot]
      - id: dredge
        do: Dredge lightly
        with: [rings, flour]
      - do: Fry in 1/2 inch oil at 350°F, 2–3 min, until golden; drain; salt at once
        with: [dredge, oil, salt]
  - title: Assemble
    ingredients:
      - salmon: 8 oz smoked salmon, bones removed
      - sprouts: Radish sprouts
      - chives: Chopped fresh chives
      - fleur: Fleur de sel
      - evoo: Extra-virgin olive oil for drizzling
    steps:
      - id: flake
        do: Flake into bite-size pieces
        with: [salmon]
      - id: top
        do: Dollop crème fraîche on each potato; top with salmon
        with: [potatoes, creme, flake]
      - do: Garnish; season; drizzle
        with: [top, sprouts, chives, shallots, fleur, evoo]
```

---

Subcategory: Vegetable
Tags: seafood, oven, fried, savory, cold
