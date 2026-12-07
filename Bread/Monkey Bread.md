# Monkey Bread

![Monkey Bread](<Monkey Bread.jpg>)

**Serves:** 12 · **Prep:** 5 min · **Cook:** 35 min · **Total:** 40 min

**Source:** <http://allrecipes.com/recipe/6925/monkey-bread-v/>

## Ingredients

- 3 (10 ounce) packages refrigerated biscuit dough
- 3/4 cup white sugar
- 3 tablespoons ground cinnamon
- 1/2 cup margarine
- 3/4 cup white sugar

## Directions

1. Mix together 3/4 cup sugar and cinnamon.
2. Quarter the biscuits with kitchen shears. Dip shears in water after each cut to keep the biscuits from getting too sticky. Dip biscuits into sugar mixture, and place in a greased tube pan. Do this until all biscuits are used.
3. Melt butter or margarine, and mix in 3/4 cup sugar. Pour mixture over biscuits.
4. Bake in a preheated 350 degree F (175 degrees C) oven for 30 to 35 minutes.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
  - Grease a tube pan
notes:
  - Dip the shears in water after each cut so the biscuits don't get too sticky.
parts:
  - ingredients:
      - sugar: 3/4 cup white sugar
      - cinnamon: 3 Tbsp ground cinnamon
      - biscuits: 3 (10 oz) packages refrigerated biscuit dough
      - margarine: 1/2 cup margarine or butter
      - sugar_glaze: 3/4 cup white sugar
    steps:
      - id: cin_sugar
        do: Mix together
        with: [sugar, cinnamon]
      - id: coat
        do: Quarter with kitchen shears; dip in cinnamon sugar; place in the pan
        with: [biscuits, cin_sugar]
      - id: glaze
        do: Melt butter; mix in sugar
        with: [margarine, sugar_glaze]
      - do: Pour over the biscuits; bake 30–35 min
        with: [coat, glaze]
```

---

Subcategory: Popovers and Yorkshire Puddings
Tags: vegetarian, oven, sweet, warm
