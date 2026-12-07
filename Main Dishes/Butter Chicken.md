# Butter Chicken

![Butter Chicken](<Butter Chicken.jpg>)

Indian chicken makhani: marinated, pan-roasted chicken in a creamy tomato-cashew sauce.

**Cuisine:** Indian · **Serves:** 4 · **Prep:** 25 min · **Cook:** 30 min · **Total:** 12 hr 55 min

**Source:** <https://www.indianhealthyrecipes.com/butter-chicken/>

## Ingredients

### First marination

- ½ kg (1.1 lbs) boneless chicken, cut into 1-inch pieces
- ½ to ¾ teaspoon Kashmiri red chili powder (or paprika)
- ¼ to ⅓ teaspoon salt
- ¾ to 1 tablespoon lemon juice

### Second marination

- ⅓ cup Greek yogurt (or hung curd)
- ¾ tablespoon ginger garlic paste
- ⅛ teaspoon turmeric (optional)
- ¾ to 1 teaspoon garam masala
- ½ teaspoon cumin powder (optional)
- 1 teaspoon coriander powder (optional)
- 1 teaspoon kasuri methi (dried fenugreek leaves, optional)
- ¾ to 1 tablespoon oil

### Sauce

- 2 to 3 tablespoons butter or ghee, divided
- 2-inch piece cinnamon (optional)
- 2 to 4 green cardamoms (optional)
- 2 to 4 cloves (optional)
- 1½ cups (130 grams) sliced onions (optional)
- 600 grams (1.3 lbs) fresh tomatoes (or 1 cup passata)
- ¾ tablespoon ginger garlic paste
- 1 to 2 green chilies, slit or chopped (optional)
- 28 whole raw cashews (42 grams, ⅓ cup), soaked in hot water
- ½ cup water, to blend
- 1 to 2 teaspoons Kashmiri chili powder
- 1 to 1½ teaspoons garam masala, divided
- 1 to 1½ teaspoons coriander powder (optional)
- ½ teaspoon cumin powder (optional)
- ½ to ¾ teaspoon salt
- 1 teaspoon sugar
- ½ tablespoon kasuri methi
- 1 cup hot water
- ⅓ cup (80 to 100 ml) heavy cream, divided
- 2 tablespoons chopped coriander leaves, to garnish

## Directions

1. Toss the chicken with lemon juice, chili powder and salt; cover and rest 20 minutes.
2. Mix in the second-marination ingredients. Cover and refrigerate at least 30 minutes, or overnight.
3. If using onion, sauté it in 1 tablespoon oil until light golden, about 7 minutes, then cool.
4. Blend the tomatoes, onion, cashews and water to a smooth purée.
5. Take the chicken out of the fridge so it warms toward room temperature.
6. Melt butter in a pan and add the whole spices. When they sizzle, add the ginger garlic paste and green chilies and fry on low for 1–2 minutes until fragrant.
7. Turn off the heat and stir in the chili powder, garam masala, cumin and coriander powder.
8. Stir in the purée, straining it if it isn't smooth. Bring to a boil, then cook partly covered on low to medium heat, stirring now and then, until thick.
9. Add the hot water and simmer 10 minutes, until the sauce thickens and fat shows on top. Remove the whole spices.
10. Heat 1 tablespoon butter or ghee in a pan. Fry the chicken in batches on medium heat, about 2 minutes per side, until the marinade dries up. It doesn't need to be fully cooked.
11. Add the chicken to the sauce, cover and simmer 5–7 minutes until tender.
12. Stir in the salt, sugar and kasuri methi; taste and adjust.
13. Turn off the heat, stir in the cream, and garnish with coriander leaves and a little more cream.

## Grid

```yaml
notes:
  - Serve with turmeric rice, cumin rice, steamed basmati rice, or butter naan.
  - For extra flavor, stir in a little more garam masala and another tablespoon of butter at the end.
  - If the sauce is too thick after adding the chicken, add up to ½ cup more hot water.
  - No cashews? Use ¼ to ⅓ cup heavy cream instead, and cut the hot water to ½ cup.
parts:
  - title: Chicken
    id: chicken
    ingredients:
      - pieces: ½ kg (1.1 lbs) boneless chicken, 1-inch pieces
      - lemon: ¾ to 1 Tbsp lemon juice
      - chili: ½ to ¾ tsp Kashmiri chili powder
      - salt: ¼ to ⅓ tsp salt
      - yogurt: ⅓ cup Greek yogurt
      - methi: 1 tsp kasuri methi (optional)
      - oil: ¾ to 1 Tbsp oil
      - turmeric: ⅛ tsp turmeric (optional)
      - gg_paste: ¾ Tbsp ginger garlic paste
      - coriander: 1 tsp coriander powder (optional)
      - cumin: ½ tsp cumin powder (optional)
      - garam: ¾ to 1 tsp garam masala
      - butter: 1 Tbsp butter or ghee
    steps:
      - id: first
        do: Toss; cover, rest 20 min
        with: [pieces, lemon, chili, salt]
      - id: second
        do: Mix in; refrigerate 30 min to overnight; bring toward room temp
        with: [first, yogurt, methi, oil, turmeric, gg_paste, coriander, cumin, garam]
      - do: Heat in a pan; fry in batches, medium heat, 2 min per side, until marinade dries (needn't cook through)
        with: [second, butter]
  - title: Tomato-cashew purée
    id: puree
    ingredients:
      - onions: 1½ cups sliced onions (optional)
      - onion_oil: 1 Tbsp oil
      - tomatoes: 600 g (1.3 lbs) fresh tomatoes
      - cashews: 28 raw cashews, soaked in hot water
      - water: ½ cup water
    steps:
      - id: saute
        do: Sauté until light golden, 7 min; cool
        with: [onions, onion_oil]
      - do: Blend smooth
        with: [saute, tomatoes, cashews, water]
  - title: Sauce
    id: sauce
    ingredients:
      - butter: 1 to 2 Tbsp butter or ghee
      - cinnamon: 2-inch piece cinnamon (optional)
      - cardamom: 2 to 4 green cardamoms (optional)
      - cloves: 2 to 4 cloves (optional)
      - gg_paste: ¾ Tbsp ginger garlic paste
      - chilies: 1 to 2 green chilies (optional)
      - chili: 1 to 2 tsp Kashmiri chili powder
      - garam: 1 to 1½ tsp garam masala
      - cumin: ½ tsp cumin powder (optional)
      - coriander: 1 to 1½ tsp coriander powder (optional)
      - hot_water: 1 cup hot water
    steps:
      - id: whole
        do: Melt butter; add whole spices until they sizzle
        with: [butter, cinnamon, cardamom, cloves]
      - id: aromatics
        do: Fry on low 1–2 min until fragrant
        with: [whole, gg_paste, chilies]
      - id: spices
        do: Turn off heat; stir in
        with: [aromatics, chili, garam, cumin, coriander]
      - id: thicken
        do: Stir in (strain if not smooth); boil, then cook partly covered on low–medium until thick
        with: [spices, puree]
      - do: Simmer 10 min until fat shows on top; remove whole spices
        with: [thicken, hot_water]
  - title: Butter Chicken
    ingredients:
      - salt: ½ to ¾ tsp salt
      - sugar: 1 tsp sugar
      - methi: ½ Tbsp kasuri methi
      - cream: ⅓ cup heavy cream
      - leaves: 2 Tbsp chopped coriander leaves
    steps:
      - id: combine
        do: Add chicken to sauce; cover, simmer 5–7 min until tender
        with: [sauce, chicken]
      - id: season
        do: Stir in; taste and adjust
        with: [combine, salt, sugar, methi]
      - do: Turn off heat; stir in most of the cream; garnish with leaves and the rest of the cream
        with: [season, cream, leaves]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, stovetop, savory, warm
