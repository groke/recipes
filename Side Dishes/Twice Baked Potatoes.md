# Twice Baked Potatoes

![Twice Baked Potatoes](<Twice Baked Potatoes.jpg>)

**Serves:** 8 · **Prep:** 30 min · **Cook:** 15 min · **Total:** 45 min

**Source:** <http://allrecipes.com/Recipe/Ultimate-Twice-Baked-Potatoes/Detail.aspx?event8=1&prop24=SR_Thumb&e11=vegetable&e8=Quick%20Search&event10=1&e7=Search%20Results&soid=sr_results_p5i12>

## Ingredients

- 4 large baking potatoes
- 8 slices bacon
- 1/2 cup sour cream
- 1/2 cup milk
- 4 tablespoons butter
- 1/2 teaspoon salt
- 1/2 teaspoon pepper
- 1 cup shredded Cheddar cheese divided
- 8 green onions sliced divided

## Directions

1. Directions
2. Preheat oven to 350 degrees F (175 degrees C).
3. Bake potatoes in preheated oven for 1 hour.
4. Meanwhile, place bacon in a large, deep skillet. Cook over medium high heat until evenly brown. Drain, crumble and set aside.
5. When potatoes are done allow them to cool for 10 minutes. Slice potatoes in half lengthwise and scoop the flesh into a large bowl; save skins. To the potato flesh add sour cream, milk, butter, salt, pepper, 1/2 of the cheese and 1/2 the green onions. Mix with a hand mixer until well blended and creamy. Spoon the mixture into the potato skins. Top each with remaining cheese, green onions and bacon.
6. Bake for another 15 minutes.

## Notes

This recipe has half the sour cream as the original

## Grid

```yaml
setup:
  - Preheat oven to 350°F
notes:
  - This recipe has half the sour cream of the original.
parts:
  - title: Bacon
    id: bacon_crumbled
    ingredients:
      - bacon: 8 slices bacon
    steps:
      - do: Cook in a large deep skillet, medium-high, until evenly brown; drain and crumble
        with: [bacon]
  - title: Potatoes
    ingredients:
      - potatoes: 4 large baking potatoes
      - sour_cream: 1/2 cup sour cream
      - milk: 1/2 cup milk
      - butter: 4 Tbsp butter
      - salt: 1/2 tsp salt
      - pepper: 1/2 tsp pepper
      - cheese: 1/2 cup shredded Cheddar
      - onions: 4 green onions, sliced
      - cheese_rest: Remaining 1/2 cup Cheddar
      - onions_rest: Remaining 4 green onions
    steps:
      - id: bake
        do: Bake 1 hr; cool 10 min
        with: [potatoes]
      - id: scoop
        do: Halve lengthwise; scoop flesh into a large bowl; save skins
        with: [bake]
      - id: mash
        do: Beat with a hand mixer until creamy
        with: [scoop, sour_cream, milk, butter, salt, pepper, cheese, onions]
      - id: fill
        do: Spoon into the skins; top each
        with: [mash, cheese_rest, onions_rest, bacon_crumbled]
      - do: Bake 15 min more
        with: [fill]
```

---

Subcategory: Potatoes
Tags: pork, oven, stovetop, savory, warm
