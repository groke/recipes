# Oreo Cupcakes

This cake is so good no frosting is needed. The frosting tastes just like Oreo cream filling.

**Cuisine:** American · **Serves:** 12 · **Prep:** 1 hr 30 min · **Cook:** 30 min · **Total:** 2 hr

## Ingredients

- Chocolate Cupcake Batter
- 1/3 cup chocolate chips, dark or milk
- 1/3 cup black cocoa powder
- 3/4 cup hot water
- 1 1/2 tsp instant espresso or instant coffee
- 3/4 cup all purpose flour
- 3/4 cup sugar
- 1/2 tsp salt
- 1/2 tsp baking soda
- 1/3 cup vegetable oil
- 2 large eggs, room temperature
- 1 tsp white vinegar
- 1 tsp vanilla extract
- 1 cup Oreos roughly chopped
- Oreo Buttercream Frosting
- 1 cup unsalter butter room temperature
- 3 1/2 cups (or 1 lb box) powdered sugar
- 1/2 tsp Salt
- 1/4 cup Heavy whipping cream
- 2 tsp Vanilla extract
- 1/2 cup well-crushed Oreo cookie crumbs
- Garnish (optional)
- roughly crushed Oreos
- ganache
- mini Oreo cookies

## Directions

1. (Time estimate is a guess)
2. You'll need:
3. A stand-up or bowl electric mixer (like a Bosch or a KitchenAid) with whisk and paddle attachments
4. Large piping bag
5. Wilton 1M piping tip
6. Cupcake Instructions:
7. Place cupcake liners in cupcake tins, set aside.
8. Add 3/4 cup of very hot water to a large bowl.
9. Stir in the coffee or espresso powder until dissolved.
10. Add chocolate chips and cocoa powder, allow to sit for 2 minutes to melt the chocolate, then stir.
11. Add remaining dry ingredients except crushed Oreos, and stir until just combined. Do not over stir!
12. Add one egg, mix. Add second egg, mix.
13. Add remaining wet ingredients and mix until the batter is smooth. Batter will be thin.
14. Fold in crushed Oreos with a spatula.
15. Preheat oven to 350 degrees.
16. Fill cupcake liners 3/4 full then bake for 18 minutes or until toothpick comes out mostly clean.
17. Allow to cool in the pan for 10 minutes then remove cupcakes from the pan and place them in the freezer for 15 minutes to accelerate the cooling process.
18. Oreo Buttercream Frosting:
19. Open the Oreo cookies and scrape out the cream filling, set the cream aside to use later.
20. Crush the cookie portion only until the crumbs are super fine so they will go through the piping tip.
21. Beat the butter on medium speed for 30 seconds with the paddle attachment until smooth.
22. Alternate slowly adding powdered sugar one cup at a time with small splashes of heavy whipping cream. Place a damp kitchen towel over the mixing bowl to reduce the powdered sugar clouds.
23. Once fully mixed, add vanilla extract and reserved Oreo centers Mix on low until the ingredients are fully incorporated.
24. If the frosting is too thick, add extra cream 1 Tablespoon at a time until desired consistency is reached.
25. If too thin, add extra powdered sugar 1/4 cup at a time.
26. Place the frosting into the piping bag.
27. Generously pipe the frosting onto the cupcakes. Top immediately with crushed Oreo pieces, a drizzle of ganache and/or mini Oreo cookies.
28. Refrigerate unused frosting.

## Grid

```yaml
setup:
  - Put liners in cupcake tins
  - Preheat oven to 350°F
notes:
  - The time estimate is a guess.
  - You'll need a stand mixer with whisk and paddle attachments, a large piping bag, and a Wilton 1M piping tip.
  - Lay a damp kitchen towel over the mixing bowl to cut down on powdered sugar clouds.
  - If the frosting is too thick, add cream 1 Tbsp at a time. If too thin, add powdered sugar 1/4 cup at a time.
  - Refrigerate unused frosting.
parts:
  - title: Cupcakes
    id: cupcakes
    ingredients:
      - hot_water: 3/4 cup very hot water
      - espresso: 1 1/2 tsp instant espresso or coffee
      - chips: 1/3 cup chocolate chips, dark or milk
      - cocoa: 1/3 cup black cocoa powder
      - flour: 3/4 cup all-purpose flour
      - sugar: 3/4 cup sugar
      - salt: 1/2 tsp salt
      - soda: 1/2 tsp baking soda
      - eggs: 2 large eggs, room temperature
      - oil: 1/3 cup vegetable oil
      - vinegar: 1 tsp white vinegar
      - vanilla: 1 tsp vanilla extract
      - oreos: 1 cup Oreos, roughly chopped
    steps:
      - id: melt
        do: Stir espresso into hot water until dissolved; add chips and cocoa, sit 2 min, stir
        with: [hot_water, espresso, chips, cocoa]
      - id: dry
        do: Stir in until just combined (don't overmix)
        with: [melt, flour, sugar, salt, soda]
      - id: wet
        do: Mix in eggs one at a time, then the rest until smooth (batter is thin)
        with: [dry, eggs, oil, vinegar, vanilla]
      - id: fold
        do: Fold in with a spatula
        with: [wet, oreos]
      - do: Fill liners 3/4 full; bake 18 min until a toothpick comes out mostly clean; cool in pan 10 min, then freeze 15 min
        with: [fold]
  - title: Oreo buttercream frosting
    id: frosting
    ingredients:
      - butter: 1 cup unsalted butter, room temperature
      - powdered: 3 1/2 cups (1 lb box) powdered sugar
      - cream: 1/4 cup heavy whipping cream
      - frost_salt: 1/2 tsp salt
      - frost_vanilla: 2 tsp vanilla extract
      - frost_oreos: Oreo cookies, enough for 1/2 cup fine crumbs
    steps:
      - id: beat
        do: Beat with paddle on medium until smooth, 30 sec
        with: [butter]
      - id: sweeten
        do: Add sugar a cup at a time, alternating with splashes of cream
        with: [beat, powdered, cream]
      - id: oreo_prep
        do: Open; scrape out the cream filling and save it; crush the cookies super fine (to pass the piping tip)
        with: [frost_oreos]
      - do: Add salt, vanilla, Oreo cream and crumbs; mix on low until incorporated
        with: [sweeten, frost_salt, frost_vanilla, oreo_prep]
  - title: Finish
    ingredients:
      - crushed: Roughly crushed Oreos (optional)
      - ganache: Ganache (optional)
      - mini: Mini Oreo cookies (optional)
    steps:
      - id: pipe
        do: Spoon frosting into the piping bag; pipe generously onto cupcakes
        with: [cupcakes, frosting]
      - do: Top right away
        with: [pipe, crushed, ganache, mini]
```

---

Subcategory: Cakes
Tags: vegetarian, oven, sweet
