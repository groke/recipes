# Lemon Bars

![Lemon Bars](<Lemon Bars.jpg>)

**Serves:** 24 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 1 hr

**Source:** <http://www.bettycrocker.com/recipes/cookie-mix-lemon-bars/ae74a74a-1a4e-44fe-b5b6-e327fce44dbd>

## Ingredients

- 1 pouch (1 lb.1.5 oz) Betty Crocker™ sugar cookie mix
- 2 tablespoons Gold Medal™ all-purpose flour
- 1/2 cup cold butter
- 4 egg yolks
- 1 can (14 oz) sweetened condensed milk (not evaporated)
- 1 tablespoon Gold Medal™ all-purpose flour
- Grated peel of 1 lemon (about 2 teaspoons)
- 1/3 cup fresh lemon juice
- 1 tablespoon powdered sugar

## Directions

1. Heat oven to 350°F. Spray bottom only of 13x9-inch pan with cooking spray.
2. In large bowl, stir cookie mix and 2 tablespoons flour. Cut in butter, using pastry blender (or pulling 2 table knives through ingredients in opposite directions), until mixture looks like fine crumbs. Press mixture in bottom of pan. Bake 13 to 15 minutes or until edges are lightly browned.
3. Meanwhile, in medium bowl, mix egg yolks, condensed milk, 1 tablespoon flour, the lemon peel and lemon juice with whisk. Pour over hot crust. Bake 18 to 20 minutes longer or until filling is set. Cool on cooling rack 1 hour. Cover; refrigerate until chilled, about 1 hour.
4. Sprinkle bars with powdered sugar. Cut into 6 rows by 4 rows. Store covered in refrigerator.
5. Heat oven to 350°F. Spray bottom only of 13x9-inch pan with cooking spray.
6. In large bowl, stir cookie mix and 2 tablespoons flour. Cut in butter, using pastry blender (or pulling 2 table knives through ingredients in opposite directions), until mixture looks like fine crumbs. Press mixture in bottom of pan. Bake 13 to 15 minutes or until edges are lightly browned.
7. Meanwhile, in medium bowl, mix egg yolks, condensed milk, 1 tablespoon flour, the lemon peel and lemon juice with whisk. Pour over hot crust. Bake 18 to 20 minutes longer or until filling is set. Cool on cooling rack 1 hour. Cover; refrigerate until chilled, about 1 hour.
8. Sprinkle bars with powdered sugar. Cut into 6 rows by 4 rows. Store covered in refrigerator.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Spray the bottom only of a 13x9-inch pan with cooking spray
notes:
  - Store covered in the refrigerator.
parts:
  - title: Crust
    ingredients:
      - mix: 1 pouch (1 lb 1.5 oz) sugar cookie mix
      - flour: 2 Tbsp all-purpose flour
      - butter: 1/2 cup cold butter
      - sugar: 1 Tbsp powdered sugar
    steps:
      - id: stir
        do: Stir in a large bowl
        with: [mix, flour]
      - id: cut_in
        do: Cut in until like fine crumbs
        with: [stir, butter]
      - id: crust
        do: Press into pan; bake 13–15 min until edges are light brown
        with: [cut_in]
      - id: bake
        do: Pour filling over hot crust; bake 18–20 min until set
        with: [crust, filling]
      - do: Cool 1 hr on a rack; chill 1 hr; sprinkle; cut 6 by 4
        with: [bake, sugar]
  - title: Filling
    id: filling
    ingredients:
      - yolks: 4 egg yolks
      - milk: 1 can (14 oz) sweetened condensed milk (not evaporated)
      - flour: 1 Tbsp all-purpose flour
      - peel: Grated peel of 1 lemon (about 2 tsp)
      - juice: 1/3 cup fresh lemon juice
    steps:
      - do: Whisk in a medium bowl
        with: [yolks, milk, flour, peel, juice]
```

---

Subcategory: Cookies and Bars
