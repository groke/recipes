# Argentine Meat Empanadas Recipe

![Argentine Meat Empanadas Recipe](<Argentine Meat Empanadas Recipe.jpg>)

**Cuisine:** Argentine · **Serves:** 10 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://allrecipes.com/recipe/12512/argentine-meat-empanadas/>

## Ingredients

- 1/2 cup shortening
- 2 onions chopped
- 1 pound lean ground beef
- 2 teaspoons Hungarian sweet paprika
- 3/4 teaspoon hot paprika
- 1/2 teaspoon crushed red pepper flakes
- 1 teaspoon ground cumin
- 1 tablespoon distilled white vinegar
- 1/4 cup raisins
- 1/2 cup pitted green olives chopped
- 2 hard-cooked eggs chopped
- salt to taste
- 1 (17.5 ounce) package frozen puff pastry sheets thawed

## Directions

1. In a saute; pan melt the shortening and add the chopped onions. Cook the onions until just before they begin to turn golden. Remove from the heat and stir in the sweet paprika, hot paprika, crushed red pepper flakes and salt to taste.
2. Spread the meat on a sieve and pour boiling water on it for partial cooking. Allow meat to cool. Place meat in a dish add salt to taste, cumin and vinegar. Mix and add the meat to the onion mixture. Mix well and place on a flat to dish to cool and harden.
3. Cut puff pastry dough into 10 round shells. Place a spoonful of the meat mixture on each round; add some of the raisins, olives and hard boiled egg. Avoid reaching the edges of the pastry with the filling because its oiliness will prevent good sealing. Slightly wet the edge of the pastry, fold in two and stick edges together. The shape should resemble that of a half-moon. You should have a 2/3 to 1/2 inch flat edge of pastry to work with. Seal by twisting edge, step by step, between thumb and index finger, making sure to add pressure before releasing the pinch and moving on to the next curl. Other sealing procedures like pinching without curling or using a fork to seal will not prevent juice leaks during baking, and empanadas must be juicy.
4. Preheat oven to 350 degrees F (180 degrees C). Place empanadas on a parchment paper lined baking sheet. Be sure to prick each empanada with a fork near the curl to allow steam to escape during baking. Glaze with egg for shine and bake until golden, about 20 to 30 minutes.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Line a baking sheet with parchment paper
notes:
  - Keep the filling away from the pastry edges; its oiliness prevents a good seal.
  - Twisting the edge is the only seal that keeps the juice in during baking; pinching or a fork will leak, and empanadas must be juicy.
parts:
  - title: Filling
    id: filling
    ingredients:
      - shortening: 1/2 cup shortening
      - onions: 2 onions, chopped
      - sweet_paprika: 2 tsp Hungarian sweet paprika
      - hot_paprika: 3/4 tsp hot paprika
      - flakes: 1/2 tsp crushed red pepper flakes
      - salt_onion: Salt to taste
      - beef: 1 lb lean ground beef
      - water: Boiling water
      - salt_meat: Salt to taste
      - cumin: 1 tsp ground cumin
      - vinegar: 1 Tbsp distilled white vinegar
    steps:
      - id: fry
        do: Melt shortening in a sauté pan; cook onions until just before golden
        with: [shortening, onions]
      - id: season_onion
        do: Off the heat, stir in
        with: [fry, sweet_paprika, hot_paprika, flakes, salt_onion]
      - id: blanch
        do: Spread meat on a sieve; pour boiling water over; cool
        with: [beef, water]
      - id: season_meat
        do: Mix in a dish
        with: [blanch, salt_meat, cumin, vinegar]
      - do: Mix well; spread on a flat dish to cool and harden
        with: [season_onion, season_meat]
  - title: Empanadas
    ingredients:
      - pastry: 1 (17.5 oz) package frozen puff pastry sheets, thawed
      - raisins: 1/4 cup raisins
      - olives: 1/2 cup pitted green olives, chopped
      - hard_eggs: 2 hard-cooked eggs, chopped
      - egg_glaze: Egg for glazing
    steps:
      - id: rounds
        do: Cut into 10 rounds
        with: [pastry]
      - id: fill
        do: Put a spoonful of filling on each round, plus some raisins, olives and egg; keep clear of the edges
        with: [rounds, filling, raisins, olives, hard_eggs]
      - id: seal
        do: Wet the edge; fold into a half-moon; seal by twisting the edge between thumb and finger
        with: [fill]
      - do: Place on the sheet; prick near the curl; brush with egg; bake 350°F 20–30 min until golden
        with: [seal, egg_glaze]
```

---

Subcategory: Meat - Other
Tags: beef, oven, stovetop, savory, warm
