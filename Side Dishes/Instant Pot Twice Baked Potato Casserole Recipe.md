# Instant Pot Twice Baked Potato Casserole Recipe

**Serves:** 6 · **Prep:** 15 min · **Cook:** 15 min · **Total:** 30 min

**Source:** <https://cookingwithjanica.com/instant-pot-twice-baked-potato-casserole-recipe/>

## Ingredients

- 3 lbs Red Potatoes
- 1 stick Butter
- 3/4 cup Water
- 3 cloves Garlic
- 1 tsp Salt
- 1/2 tsp Pepper
- 3/4 cup Milk
- 3/4 cup Sour Cream
- 8 pieces of bacon cooked and chopped
- Add more salt to taste (I usually add 1-2 tsp mor
- 1.5 cups Shredded Cheese + 1/2 Cup for topping (I use a ch
- 6 Green Onions chopped

## Directions

1. Wash your potatoes then cut them into quarters. Add the cut potatoes, butter, water, garlic, salt, and pepper to the Instant Pot. Seal the lid and set to cook for 6 minutes on high pressure. (Make sure your knob is set to "sealing") When the potatoes are done cooking, switch the steam to vent. Once that is complete, open the pot and add the milk and sour cream. Mash with a potato masher or use a handheld mixer. Add in the half the green onions, half the bacon and 1.5 cups of cheese. Use a spatula or spoon to combine well. (Add more salt & pepper to taste, if needed) Place in a baking dish (I use an 8x8) top with the additional cheese, bacon and green onions. Bake at 350 F for 20 minutes. Serve & enjoy immediately.

## Grid

```yaml
setup:
  - Preheat oven to 350°F
parts:
  - ingredients:
      - potatoes: 3 lbs red potatoes, washed and quartered
      - butter: 1 stick butter
      - water: 3/4 cup water
      - garlic: 3 cloves garlic
      - salt: 1 tsp salt
      - pepper: 1/2 tsp pepper
      - milk: 3/4 cup milk
      - sour_cream: 3/4 cup sour cream
      - onions_half: Half of 6 green onions, chopped
      - bacon_half: Half of 8 slices bacon, cooked and chopped
      - cheese: 1 1/2 cups shredded cheese
      - salt_more: More salt and pepper to taste (often 1–2 tsp more salt)
      - cheese_top: 1/2 cup shredded cheese
      - bacon_rest: Rest of the bacon
      - onions_rest: Rest of the green onions
    steps:
      - id: pressure
        do: Pressure cook on high 6 min (knob on sealing); vent steam, open
        with: [potatoes, butter, water, garlic, salt, pepper]
      - id: mash
        do: Add; mash with a potato masher or hand mixer
        with: [pressure, milk, sour_cream]
      - id: mix
        do: Add; combine well with a spatula; season to taste
        with: [mash, onions_half, bacon_half, cheese, salt_more]
      - id: top
        do: Spread in a baking dish (8x8); top with
        with: [mix, cheese_top, bacon_rest, onions_rest]
      - do: Bake 350°F 20 min; serve right away
        with: [top]
```

---

Tags: pork, instant-pot, oven, savory, warm
