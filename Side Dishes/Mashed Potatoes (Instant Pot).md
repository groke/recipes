# Mashed Potatoes (Instant Pot)

![Mashed Potatoes (Instant Pot)](<Mashed Potatoes (Instant Pot).jpg>)

**Serves:** 6 · **Prep:** 30 min · **Cook:** 15 min · **Total:** 45 min

**Source:** <http://www.pressurecookrecipes.com/pressure-cooker-mashed-potatoes/>

## Ingredients

- 4 russet potatoes or 6 Yukon gold peeled and quartered
- 1 cup water
- 100 ml milk
- 2 tablespoons unsalted butter
- 2 cloves garlic minced
- 2 tablespoons grated Parmesan cheese
- Kosher salt and pepper to taste

## Directions

1. Fill the pressure cooker with 1 cup of water.Place the steamer trivet in the pot and add quartered potatoes in the steamer trivet.Close the lid. Cook in high pressure for 8 minutes with an Electric Pressure Cooker, then quick release.While the potatoes are cooking, heat a small sauce pan over medium heat. Melt the butter and add the garlic. Add a pinch of kosher salt. Sauté the garlic for 1 to 2 minutes until fragrant and golden in color. Add the milk and deglaze the pan. Remove mixture from heat when it is hot.Remove the lid. Mash the cooked potatoes in a medium mixing bowl with a potato masher. Add half of the garlic butter mixture to the bowl. Continue to mash, stir, and add the mixture until desired consistency. Add Parmesan cheese. Taste and season with salt and pepper.Serve warm and EAT!

## Grid

```yaml
parts:
  - title: Garlic butter milk
    id: garlic_milk
    ingredients:
      - butter: 2 Tbsp unsalted butter
      - garlic: 2 cloves garlic, minced
      - salt: Pinch of kosher salt
      - milk: 100 ml milk
    steps:
      - id: melt
        do: Melt in a small saucepan over medium heat
        with: [butter]
      - id: saute
        do: Add; sauté 1–2 min until fragrant and golden
        with: [melt, garlic, salt]
      - do: Add to deglaze; take off the heat when hot
        with: [saute, milk]
  - title: Mashed potatoes
    ingredients:
      - water: 1 cup water
      - potatoes: 4 russet or 6 Yukon gold potatoes, peeled and quartered
      - parmesan: 2 Tbsp grated Parmesan
      - salt_pepper: Kosher salt and pepper to taste
    steps:
      - id: cook
        do: Water in the pot, potatoes on the steamer trivet; high pressure 8 min, quick release
        with: [water, potatoes]
      - id: mash
        do: Mash in a bowl; add the garlic milk a half at a time, mashing to the texture you want
        with: [cook, garlic_milk]
      - do: Stir in; season to taste; serve warm
        with: [mash, parmesan, salt_pepper]
```

---

Subcategory: Potatoes
Tags: vegetarian, instant-pot, stovetop, quick, savory, warm
