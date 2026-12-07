# Vince's Ham-and-Cheese Croquettes

![Vince's Ham-and-Cheese Croquettes](<Vince's Ham-and-Cheese Croquettes.jpg>)

**Serves:** 20 · **Prep:** 15 min · **Cook:** 15 min · **Total:** 30 min

**Source:** <http://www.foodnetwork.com/recipes/vinces-ham-and-cheese-croquettes-recipe>

## Ingredients

- 3 tablespoons unsalted butter
- 1/2 cup chopped onion
- 3/4 cup all-purpose flour
- 1/2 teaspoon cayenne pepper
- Kosher salt
- 1 cup milk
- 1 cup diced thinly sliced ham
- 1/2 cup grated white cheddar cheese
- 1/2 teaspoon chopped fresh thyme
- 3 small cloves garlic smashed
- 1 10-ounce box frozen peas
- 3/4 cup low-sodium chicken broth
- 1 teaspoon grated lemon zest
- Freshly ground pepper
- Vegetable oil for frying
- 2 large eggs beaten
- 1 sleeve saltines (40 crackers) roughly crushed

## Directions

1. Melt the butter in a small saucepan over medium heat. Add the onion; cook until soft, about 5 minutes. Add 1/2 cup flour, the cayenne pepper and 1/2 teaspoon salt; cook, stirring with a wooden spoon to make a dry, stiff mixture, about 3 minutes. Gradually whisk in the milk to make a smooth paste. Stir until the batter forms a ball, about 3 more minutes. Remove from the heat; stir in the ham, cheese and thyme. Spread the mixture evenly into a greased 8-inch square baking pan. Cool, then refrigerate until firm, at least 45 minutes and up to 1 day. Meanwhile, make the pea sauce: Bring 3 cups water and the garlic to a boil in a saucepan. Add the peas; cook until thawed, 30 seconds. Drain, then transfer the peas and garlic to a blender. Add the broth and lemon zest; puree until smooth. Season with salt and pepper and set aside. Heat about 3 inches of oil to 340 degrees in a saucepan over medium-high heat. Place the remaining 1/4 cup flour, the eggs and the saltine crumbs in 3 separate shallow dishes. Cut the chilled dough into 20 4-inch-long croquettes. Dredge each in flour, then dip in the eggs, letting the excess drip off, and roll in the saltines. Fry the croquettes in the oil in batches until golden brown. Drain on a paper-towel-lined plate. Season with salt and serve with the pea sauce. Photograph by Kate Sears

## Grid

```yaml
setup:
  - Grease an 8-inch square baking pan
parts:
  - title: Croquette dough
    id: dough
    ingredients:
      - butter: 3 Tbsp unsalted butter
      - onion: 1/2 cup chopped onion
      - flour: 1/2 cup all-purpose flour
      - cayenne: 1/2 tsp cayenne pepper
      - salt: 1/2 tsp kosher salt
      - milk: 1 cup milk
      - ham: 1 cup diced thinly sliced ham
      - cheddar: 1/2 cup grated white cheddar
      - thyme: 1/2 tsp chopped fresh thyme
    steps:
      - id: soften
        do: Melt butter in a small saucepan, medium heat; cook onion until soft, 5 min
        with: [butter, onion]
      - id: roux
        do: Add; stir with a wooden spoon to a dry, stiff mixture, 3 min
        with: [soften, flour, cayenne, salt]
      - id: batter
        do: Gradually whisk in to a smooth paste; stir until it forms a ball, 3 min
        with: [roux, milk]
      - id: mix
        do: Off heat, stir in
        with: [batter, ham, cheddar, thyme]
      - do: Spread in the pan; cool, then refrigerate until firm, 45 min to 1 day
        with: [mix]
  - title: Pea sauce
    id: pea_sauce
    ingredients:
      - water: 3 cups water
      - garlic: 3 small cloves garlic, smashed
      - peas: 1 (10 oz) box frozen peas
      - broth: 3/4 cup low-sodium chicken broth
      - zest: 1 tsp grated lemon zest
      - salt_pepper: Salt and pepper
    steps:
      - id: boil
        do: Bring to a boil in a saucepan
        with: [water, garlic]
      - id: cook
        do: Add; cook until thawed, 30 sec; drain
        with: [boil, peas]
      - id: puree
        do: Purée smooth in a blender
        with: [cook, broth, zest]
      - do: Season; set aside
        with: [puree, salt_pepper]
  - title: Croquettes
    ingredients:
      - oil: Vegetable oil, about 3 inches deep
      - flour: 1/4 cup all-purpose flour (the rest)
      - eggs: 2 large eggs, beaten
      - saltines: 1 sleeve saltines (40), roughly crushed
      - salt: Kosher salt
    steps:
      - id: heat
        do: Heat to 340°F in a saucepan, medium-high
        with: [oil]
      - id: coat
        do: Cut into 20 4-inch croquettes; dredge in flour, dip in egg (let drip), roll in saltines
        with: [dough, flour, eggs, saltines]
      - id: fry
        do: Fry in batches until golden brown; drain on paper towels
        with: [heat, coat]
      - do: Season; serve with the pea sauce
        with: [fry, salt, pea_sauce]
```

---

Tags: pork, stovetop, fried, savory, warm, make-ahead
