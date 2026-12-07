# Instant Pot Crustless Chicken Pot Pie

like chicken stew

**Cuisine:** American · **Serves:** 8 · **Prep:** 20 min · **Cook:** 40 min · **Total:** 1 hr

## Ingredients

- 1 and 3/4 cups chicken broth
- 6 medium potatoes peeled and cubed
- 2 cups baby carrots
- 1/2 cup onion, minced
- 10 chicken tenderloins, thawed
- 1 tsp salt
- 1 cup peas, frozen
- 1 cup milk
- 2 Tbsp butter
- 2 Tbsp flour

## Directions

1. Add broth, potatoes, carrots, onion, chicken tenders, and salt to the Instant Pot. Cook on Manual HIGH for 3 minutes.
2. Combine the butter and flour into a paste. Natural pressure release for 6 minutes then quick release.
3. Remove chicken tenderloins, rest for 5 minutes, shred, and set aside.
4. Add frozen peas to the pot to bring down the temperature so the milk doesn't curdle. Then add the milk, stir to combine.
5. Turn the saute function on. Once the liquid starts to bubble add the butter paste and stir until melted and the sauce has thickened.
6. Add chicken back into the pot, stir to combine.
7. Serve with a bread product like biscuits or dinner rolls or in a pie crust if desired.

## Grid

```yaml
notes:
  - Serve with biscuits or dinner rolls, or in a pie crust if you like.
parts:
  - ingredients:
      - broth: 1 3/4 cups chicken broth
      - potatoes: 6 medium potatoes, peeled and cubed
      - carrots: 2 cups baby carrots
      - onion: 1/2 cup minced onion
      - chicken: 10 chicken tenderloins, thawed
      - salt: 1 tsp salt
      - peas: 1 cup frozen peas
      - milk: 1 cup milk
      - butter: 2 Tbsp butter
      - flour: 2 Tbsp flour
    steps:
      - id: pressure
        do: Cook on Manual HIGH 3 min; natural release 6 min, then quick release
        with: [broth, potatoes, carrots, onion, chicken, salt]
      - id: cool
        do: Take out the chicken, rest 5 min and shred; add peas to cool the pot so the milk won't curdle, then stir in milk
        with: [pressure, peas, milk]
      - id: paste
        do: Mix into a paste
        with: [butter, flour]
      - id: thicken
        do: Turn on sauté; when it bubbles, stir in the paste until melted and thickened
        with: [cool, paste]
      - do: Stir the shredded chicken back in
        with: [thicken]
```

---

Subcategory: Soups and Stews - Other
Tags: chicken, instant-pot, savory, warm
