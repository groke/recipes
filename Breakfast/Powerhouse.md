# Powerhouse

also known as Camel's Eye, egg in a hole

**Serves:** 2 · **Prep:** 10 min · **Cook:** 30 min · **Total:** 10 min

## Ingredients

- 2 eggs
- 2 slices American cheese
- 2 slices of bread
- butter

## Directions

1. Lightly butter both sides of each slice of bread. Cut out a circle from the middle of each slice – a circle cookie cutter helps nicely. On a skillet or griddle, place slices of bread (and cut-outs if desired), put one shelled egg inside each circle cut-out, and cook at medium heat until egg white is stable and turning opaque. Flip and continue cooking until egg is cooked through. Top with cheese as soon as you have flipped each slice of bread. Serve hot with syrup.
2. Variation: dip in french toast batter instead of using butter.

## Grid

```yaml
notes:
  - "Variation: dip the bread in French toast batter instead of buttering it."
parts:
  - ingredients:
      - bread: 2 slices bread
      - butter: Butter
      - eggs: 2 eggs
      - cheese: 2 slices American cheese
      - syrup: Syrup
    steps:
      - id: prep
        do: Butter both sides lightly; cut a circle from the middle (a round cookie cutter helps)
        with: [bread, butter]
      - id: cook
        do: Put on a skillet or griddle (cut-outs too, if you like); crack an egg into each hole; cook on medium until the white turns opaque
        with: [prep, eggs]
      - id: flip
        do: Flip; top with cheese right away; cook until egg is done
        with: [cook, cheese]
      - do: Serve hot with syrup
        with: [flip, syrup]
```

---

Subcategory: Egg Dishes
Tags: vegetarian, stovetop, quick, savory, warm
