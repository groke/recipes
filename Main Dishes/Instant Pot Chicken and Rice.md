# Instant Pot Chicken and Rice

Tastes like homemade Rice-a-Roni

**Cuisine:** American · **Serves:** 8 · **Prep:** 20 min · **Cook:** 41 min · **Total:** 1 hr 1 min

## Ingredients

- 4 medium Chicken breasts boneless and skinless
- 4 Tbsp olive oil
- 2 tsp salt
- 2 tsp Italian blend seasoning
- 2 tsp garlic powder
- 1 tsp onion powder
- 1 tsp paprika
- 1 tsp Italian blend seasoning
- 2 cups long grain rice
- 2 Tbsp butter
- 1 Tbsp garlic minced
- 4 cups chicken bone broth

## Directions

1. In a small bowl, mix together salt, Italian seasoning, garlic powder, onion powder, and paprika.
2. Use 2 Tbsp of the oil to coat the chicken. Sprinkle the seasoning mixture onto the chicken.
3. Set Instant Pot to SAUTE on medium heat, drizzle pan with the other 2 Tbsp of the oil. Once hot, add chicken to pot, brown for 2 minutes on each side then transfer to a plate.
4. Add butter and minced garlic to the pot. Saute one minute then add the rice, any remaining seasoning mixture, and chicken bone broth. Give it a quick stir and make sure all the rice grains are in the broth.
5. Place a steam rack over the rice with the handles up; add chicken onto the rack. Put the lid on the pot.
6. Set to PRESSURE COOK for 5 minutes. Cook, then do a NATURAL RELEASE for 5 minutes. Remove lid.
7. Transfer chicken to a cutting board and tent with aluminum foil; allow to rest 10 minutes then shred chicken.
8. Fluff rice with a fork, add chicken to rice. Serve with vegetables.

## Grid

```yaml
notes:
  - Serve with vegetables.
parts:
  - ingredients:
      - salt: 2 tsp salt
      - italian: 2 tsp + 1 tsp Italian blend seasoning
      - garlic_powder: 2 tsp garlic powder
      - onion_powder: 1 tsp onion powder
      - paprika: 1 tsp paprika
      - chicken: 4 medium chicken breasts, boneless and skinless
      - oil_coat: 2 Tbsp olive oil
      - oil_pot: 2 Tbsp olive oil
      - butter: 2 Tbsp butter
      - garlic: 1 Tbsp garlic, minced
      - rice: 2 cups long grain rice
      - broth: 4 cups chicken bone broth
    steps:
      - id: seasoning
        do: Mix in a small bowl
        with: [salt, italian, garlic_powder, onion_powder, paprika]
      - id: coat
        do: Coat chicken with oil; sprinkle with the seasoning
        with: [chicken, oil_coat, seasoning]
      - id: heat
        do: Heat in the pot on SAUTE, medium
        with: [oil_pot]
      - id: brown
        do: Brown 2 min per side; set aside on a plate
        with: [coat, heat]
      - id: aromatics
        do: Sauté in the pot 1 min
        with: [butter, garlic]
      - id: rice_in
        do: Stir in with any leftover seasoning; make sure all the rice is under the broth
        with: [aromatics, rice, broth]
      - id: pressure
        do: Set chicken on a steam rack over the rice; pressure cook 5 min; natural release 5 min
        with: [rice_in, brown]
      - do: Rest chicken 10 min under foil, then shred; fluff rice; stir in the chicken
        with: [pressure]
```

---

Subcategory: Poultry - Chicken
Tags: chicken, instant-pot, savory, warm
