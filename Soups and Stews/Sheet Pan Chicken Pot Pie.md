# Sheet Pan Chicken Pot Pie

![Sheet Pan Chicken Pot Pie](<Sheet Pan Chicken Pot Pie.jpg>)

family favorite

**Cuisine:** American · **Serves:** 8 · **Prep:** 50 min · **Cook:** 25 min · **Total:** 1 hr 15 min

**Source:** <https://www.sixsistersstuff.com/recipe/sheet-pan-chicken-pot-pie-recipe/>

## Ingredients

- 2 Tablespoons butter
- 4 celery stalks (diced)
- 6 carrots, (sliced)
- 1 sweet onion (diced)
- 2 red potatoes (diced)
- 2 teaspoons minced garlic
- 1 teaspoon salt
- pepper to taste
- 1/4 cup flour
- 2 cups chicken broth
- 1 (8 ounce) package cream cheese
- 2 cups rotisserie chicken (shredded)
- 1/2 cup frozen peas
- 1 (17.3 ounce) package Pepperidge Farm Puff Pastry S
- 1 egg
- 2 Tablespoons fresh parsley (finely minced)
- 1 teaspoon Herbes de Provence

## Directions

1. Remove puff pastry from freezer, carton, and paper wrapper to thaw.
2. Melt butter in a large saucepan over medium-high heat. Add celery, carrots, onion and potatoes. Saute for 8-10 minutes, or until vegetables begin to soften.
3. Add garlic and season with salt and pepper. Mix in flour, chicken broth and cream cheese. Let cook for 5 more minutes, stirring constantly.
4. Fold in chicken, Herbes de Provence, and peas. Pour mixture into a baking sheet sprayed with nonstick cooking spray.
5. Preheat oven to 400 degrees.
6. Roll out two puff pastry sheets to the width of the sheet pan, cut into 1-inch strips and lay over filling.Use a sharp knife to cut off any excess dough hanging over the sides.
7. Whisk egg in a small bowl and brush over the top of the pot pie. Lightly salt the top of the pot pie.
8. Bake for 30 minutes, or until the top is golden brown. Remove from oven, garnish with fresh parsley and serve.

## Grid

```yaml
setup:
  - Thaw the puff pastry out of its carton and paper wrapper
  - Preheat oven to 400°F
  - Spray a sheet pan with nonstick cooking spray
parts:
  - title: Filling
    id: filling
    ingredients:
      - butter: 2 Tbsp butter
      - celery: 4 celery stalks, diced
      - carrots: 6 carrots, sliced
      - onion: 1 sweet onion, diced
      - potatoes: 2 red potatoes, diced
      - garlic: 2 tsp minced garlic
      - salt: 1 tsp salt
      - pepper: Pepper to taste
      - flour: 1/4 cup flour
      - broth: 2 cups chicken broth
      - cream_cheese: 1 (8 oz) package cream cheese
      - chicken: 2 cups rotisserie chicken, shredded
      - herbes: 1 tsp Herbes de Provence
      - peas: 1/2 cup frozen peas
    steps:
      - id: saute
        do: Melt butter in a large saucepan over medium-high; sauté 8–10 min until starting to soften
        with: [butter, celery, carrots, onion, potatoes]
      - id: sauce
        do: Add garlic and season; mix in the rest; cook 5 min, stirring constantly
        with: [saute, garlic, salt, pepper, flour, broth, cream_cheese]
      - do: Fold in; pour onto the sheet pan
        with: [sauce, chicken, herbes, peas]
  - title: Pot Pie
    ingredients:
      - pastry: 1 (17.3 oz) package Pepperidge Farm puff pastry sheets
      - egg: 1 egg
      - salt_top: Pinch of salt
      - parsley: 2 Tbsp fresh parsley, finely minced
    steps:
      - id: strips
        do: Roll 2 sheets to the pan's width; cut into 1-inch strips; lay over the filling; trim the overhang
        with: [filling, pastry]
      - id: glaze
        do: Whisk egg and brush over the top; salt lightly
        with: [strips, egg, salt_top]
      - id: bake
        do: Bake 400°F 30 min until golden brown
        with: [glaze]
      - do: Garnish and serve
        with: [bake, parsley]
```

---

Subcategory: Cream-style Soups
Tags: chicken, oven, stovetop, savory, warm
