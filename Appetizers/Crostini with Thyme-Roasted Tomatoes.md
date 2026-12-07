# Crostini with Thyme-Roasted Tomatoes

![Crostini with Thyme-Roasted Tomatoes](<Crostini with Thyme-Roasted Tomatoes.jpg>)

**Serves:** 8 · **Prep:** 15 min · **Cook:** 15 min · **Total:** 30 min

**Source:** <http://www.foodnetwork.com/recipes/food-network-kitchen/crostini-with-thyme-roasted-tomatoes-recipe>

## Ingredients

- 4 plum tomatoes halved lengthwise
- Extra-virgin olive oil for drizzling
- Kosher or sea salt and freshly ground pepper
- 1 teaspoons dried thyme
- 8 1/2-inch-thick slices baguette cut on the bias
- 1 clove garlic

## Directions

1. Preheat the oven to 275 degrees. Place the tomatoes cut-side up in a shallow baking dish. Drizzle with olive oil and sprinkle with salt, pepper and the thyme. Roast 1 hour 30 minutes to 2 hours, or until the tomatoes are very soft and slightly shrunken. Increase the oven temperature to 400 degrees. Place the baguette slices on a baking sheet, drizzle with olive oil and bake until golden brown, about 10 minutes. Rub the crostini with garlic and top each with a roasted tomato. Photograph by Jim Franco

## Grid

```yaml
setup:
  - Preheat oven to 275°F
parts:
  - ingredients:
      - tomatoes: 4 plum tomatoes, halved lengthwise
      - oil_tom: Olive oil for drizzling
      - salt_pepper: Kosher or sea salt and freshly ground pepper
      - thyme: 1 tsp dried thyme
      - baguette: 8 baguette slices, 1/2 inch thick, cut on the bias
      - oil_bread: Rest of the olive oil
      - garlic: 1 clove garlic
    steps:
      - id: arrange
        do: Place cut-side up in a shallow baking dish
        with: [tomatoes]
      - id: season
        do: Drizzle with oil; sprinkle with salt, pepper and thyme
        with: [arrange, oil_tom, salt_pepper, thyme]
      - id: roast
        do: Roast 275°F 1½–2 hr until very soft and slightly shrunken
        with: [season]
      - id: drizzle
        do: Place on a baking sheet; drizzle with oil
        with: [baguette, oil_bread]
      - id: toast
        do: Raise oven to 400°F; bake about 10 min until golden brown
        with: [drizzle]
      - id: rub
        do: Rub the crostini with garlic
        with: [toast, garlic]
      - do: Top each with a roasted tomato
        with: [rub, roast]
```

---

Tags: vegetarian, oven, savory, warm
