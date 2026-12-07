# Oreo Balls

**Serves:** 30 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 Package regular size Oreo cookies (~36) crushed
- 1 (8 ounce) package cream cheese softened
- 1 Package white almond bark
- 1 Package chocolate almond bark

## Directions

1. Using a blender or hand held mixer, mix Oreos and cream cheese together.
2. Roll into walnut size balls.
3. Chill for an hour.
4. Melt approximately 3/4 package of white almond bark.
5. Stick a toothpick in an Oreo ball and dip it in the melted white almond bark.
6. Allow to harden on wax paper.
7. Takes about 15 min.
8. While waiting, melt about 1/4 package of chocolate almond bark.
9. When Oreo balls are no longer sticky to the touch, decorate with drizzles of chocolate and white almond bark.
10. I just use a sandwich bag with a tiny hole cut in one corner to drizzle the almond bark.

## Grid

```yaml
parts:
  - ingredients:
      - oreos: 1 package regular-size Oreo cookies (~36), crushed
      - cream_cheese: 1 (8 oz) package cream cheese, softened
      - white_bark: About 3/4 package white almond bark
      - choc_bark: About 1/4 package chocolate almond bark
      - white_rest: Rest of the white almond bark
    steps:
      - id: mix
        do: Mix with a blender or hand mixer
        with: [oreos, cream_cheese]
      - id: roll
        do: Roll into walnut-size balls; chill 1 hour
        with: [mix]
      - id: melt_white
        do: Melt
        with: [white_bark]
      - id: dip
        do: Dip each ball on a toothpick; set on wax paper until no longer sticky (about 15 min)
        with: [roll, melt_white]
      - id: melt_drizzle
        do: Melt each; put in sandwich bags with a tiny corner cut off
        with: [choc_bark, white_rest]
      - do: Drizzle over the balls
        with: [dip, melt_drizzle]
```

---

Subcategory: Candies
Tags: vegetarian, sweet, cold
