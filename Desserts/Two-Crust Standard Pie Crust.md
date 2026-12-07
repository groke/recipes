# Two-Crust Standard Pie Crust

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 2/3 cup Shortening
- 1 Tbsp Shortening
- 2 cup all-purpose flour
- 1 tsp salt
- 4-5 Tbsp cold water

## Directions

1. Cut shortening into flour and salt until particles are size of small peas. Add water 1 Tbsp at a time, tossing with fork until all flour is moistened and pastry almost cleans side of the bowl.
2. Gather pastry into a ball; shape into flattened round on lightly floured board. Divide pastry into halves and shape into 2 rounds Roll pastry 2 inches larger than inverted pie plate with floured rolling pin. Fold pastry into quarters; unfold and ease into pie plate, pressing firmly against bottom and side.
3. Turn desired filling into pastry-lined pie plate. Trim overhang edge of pastry ½ inch from rim of plate. Roll other round of pastry. Fold into quarters; cut slits so steam can escape. Place over filling and unfold. Trim overhanging edge of pastry 1 inch from rim of plate. Fold and roll top edge under lower edge, pressing on rim to seal; flute. If possible, hook fluted edge of pie plate to prevent crust from shrinking and help retain its shape. Cover edge with aluminum foil to prevent excessive browning; remove foil during last 15 minutes of baking. Bake as directed.
4. Baked Pie Shell: Prick bottom and side of crust thoroughly with fork. Bake at 475 until lightly brown, 8 to 10 minutes; cool.

## Grid

```yaml
notes:
  - "Baked pie shell: prick bottom and side well with a fork; bake at 475°F until lightly browned, 8–10 min; cool."
  - If you can, hook the fluted edge over the rim of the pie plate so the crust keeps its shape and doesn't shrink.
parts:
  - ingredients:
      - shortening: 2/3 cup shortening
      - shortening2: 1 Tbsp shortening
      - flour: 2 cups all-purpose flour
      - salt: 1 tsp salt
      - water: 4–5 Tbsp cold water
      - filling: Pie filling
    steps:
      - id: cut
        do: Cut shortening into flour and salt until pea-size; add water 1 Tbsp at a time, tossing with a fork, until pastry almost cleans the bowl
        with: [shortening, shortening2, flour, salt, water]
      - id: divide
        do: Gather into a ball; flatten on a floured board; divide into 2 rounds
        with: [cut]
      - id: bottom
        do: Roll one round 2 inches larger than the pie plate; fold in quarters, unfold into plate, press against bottom and side
        with: [divide]
      - id: fill
        do: Turn filling into crust; trim overhang 1/2 inch from rim
        with: [bottom, filling]
      - do: Roll other round; fold in quarters, cut slits, unfold over filling; trim 1 inch from rim, fold under bottom edge, seal and flute; cover edge with foil (remove last 15 min); bake as directed
        with: [fill]
```

---

Subcategory: Pies
Tags: vegetarian, oven, quick
