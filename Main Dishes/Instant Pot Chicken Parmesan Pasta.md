# Instant Pot Chicken Parmesan Pasta

![Instant Pot Chicken Parmesan Pasta](<Instant Pot Chicken Parmesan Pasta.jpg>)

**Serves:** 8 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <https://damndelicious.net/2016/08/05/slow-cooker-chicken-parmesan-pasta/>

## Ingredients

- 4 boneless, skinless chicken breasts
- Salt & Pepper
- 2 (28-ounce) cans Crushed tomatoes
- 1 onion diced
- 1 tablespoon dried basil
- 1 teaspoon dried oregano
- 1 teaspoon dried parsley
- 1/2 teaspoon crushed red pepper flakes optional
- 1 pound penne
- 1 1/2 cups shredded mozzarella cheese
- 1/4 cup freshly grated Parmesan cheese
- 2 tablespoons chopped fresh parsley leaves

### Instant Pot also needs

- 1 tablespoon oil
- 3 cups water or broth

## Directions

### Instant Pot

1. Set to Sauté. Heat a tablespoon of oil, add the diced onion, and cook 5 minutes until soft and translucent.
2. Add the dried basil, oregano, dried parsley, and red pepper flakes. Stir for 30 seconds, until they smell strong. Turn Sauté off.
3. **Raw chicken:** Pour in 1 cup water or broth and scrape the bottom of the pot clean. Season the chicken breasts with salt and pepper and lay them in. Lock the lid, high pressure 10 minutes, natural release 10 minutes, then quick release the rest. Remove the chicken to a plate and shred with two forks. Leave the liquid in the pot. **Canned chicken:** instead, pour in 1 cup water or broth and scrape the bottom clean. Drain the chicken and set it aside (rinse it if the brand is salty). It goes in at step 7.
4. Add 2 more cups water or broth, then stir in the full pound of dry penne. Press it down so it's submerged. Add a splash more liquid if any pasta is sitting above the surface.
5. Pour both cans of crushed tomatoes over the top and do not stir. The tomatoes need to float above the thin liquid or the pot will scorch and throw a burn error.
6. Lock the lid, high pressure 4 minutes. Quick release as soon as it beeps, in short bursts if starch spits from the valve.
7. Stir everything together, then fold in the chicken. It'll look soupy at this point, which is correct.
8. Scatter the mozzarella and parmesan over the top, put the lid back on with the pot off, and wait 5 to 10 minutes. The cheese melts and the pasta absorbs the extra liquid.
9. Taste and salt now, not earlier. Top with fresh parsley.
10. Don't fill past the half line, since pasta foams under pressure. If your penne box lists an al dente time other than 11 minutes, use half that minus a minute for step 6.

### Slow cooker

1. Season chicken with salt and pepper, to taste. Place chicken into a 6-qt slow cooker. In a large bowl, combine crushed tomatoes, onion, basil, oregano, parsley and red pepper flakes, if using. Stir into the slow cooker and gently toss to combine. Cover and cook on low heat for 4 hours. Remove chicken from the slow cooker and shred, using two forks. In a large pot of boiling salted water, cook pasta according to package instructions; drain well. Stir pasta and chicken into the slow cooker; top with cheeses. Cover and cook on low heat for an additional 10-20 minutes, or until the cheeses have melted. Serve immediately, garnished with parsley, if desired.

## Grid

```yaml
notes:
  - This grid covers the Instant Pot method. For the slow cooker method, follow the Directions.
  - Canned chicken works too. Skip pressure-cooking it; drain it, and fold it in where the shredded chicken goes.
  - Don't fill past the half line, since pasta foams under pressure.
  - If your penne box lists an al dente time other than 11 minutes, pressure-cook for half that minus a minute.
parts:
  - title: Chicken and broth
    id: cooked
    ingredients:
      - oil: 1 Tbsp oil
      - onion: 1 onion, diced
      - basil: 1 Tbsp dried basil
      - oregano: 1 tsp dried oregano
      - parsley: 1 tsp dried parsley
      - pepper_flakes: 1/2 tsp crushed red pepper flakes (optional)
      - broth: 1 cup water or broth
      - chicken: 4 boneless, skinless chicken breasts
      - salt_pepper: Salt and pepper
    steps:
      - id: saute
        do: Sauté 5 min until soft
        with: [oil, onion]
      - id: spices
        do: Stir in 30 sec until fragrant; turn Sauté off
        with: [saute, basil, oregano, parsley, pepper_flakes]
      - id: deglaze
        do: Pour in; scrape the bottom clean
        with: [spices, broth]
      - id: seasoned
        do: Season
        with: [chicken, salt_pepper]
      - do: Lay chicken in; high pressure 10 min, natural release 10 min, then quick release; remove chicken and shred (leave liquid in pot)
        with: [deglaze, seasoned]
  - title: Chicken Parmesan Pasta
    ingredients:
      - more_broth: 2 cups water or broth
      - penne: 1 lb penne
      - tomatoes: 2 (28 oz) cans crushed tomatoes
      - mozzarella: 1 1/2 cups shredded mozzarella
      - parmesan: 1/4 cup freshly grated Parmesan
      - salt: Salt to taste
      - fresh_parsley: 2 Tbsp chopped fresh parsley
    steps:
      - id: layer
        do: Add liquid and penne, pressed under; pour tomatoes on top (don't stir)
        with: [cooked, more_broth, penne, tomatoes]
      - id: pressure
        do: High pressure 4 min; quick release
        with: [layer]
      - id: stir
        do: Stir; fold in the shredded chicken (it looks soupy)
        with: [pressure]
      - id: cheese
        do: Scatter on; lid on, pot off, 5–10 min
        with: [stir, mozzarella, parmesan]
      - do: Salt to taste; top with parsley
        with: [cheese, salt, fresh_parsley]
```

---

Subcategory: Pasta
Tags: chicken, instant-pot, slow-cooker, stovetop, savory, warm
