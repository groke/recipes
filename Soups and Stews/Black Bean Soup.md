# Black Bean Soup

![Black Bean Soup](<Black Bean Soup.jpg>)

**Serves:** 4 · **Prep:** 10 min · **Cook:** 9 hr 50 min · **Total:** 10 hr

## Ingredients

- 2 (8 oz.) cans drained and rinsed black beans or 1 cup dry
- 1 pound chicken frozen
- 4 cups chicken broth
- 1 (16 oz)jar prepared salsa
- 1 cup frozen corn
- 1 1/2 tsp cumin
- sour cream
- shredded cheddar cheese
- avocado slices
- cilantro

## Directions

1. You will need a 4 quart or larger crock pot. Soak the black beans overnight in enough water to cover and another 2 inches. In the morning, drain the water and rinse the beans. Or, if you don't have hard water or live in a high altitude, you can quick soak the beans by pouring boiling water over them and let them sit for two hours.
2. Drain and rinse the beans. Put in crockpot with chicken, broth, salsa, corn and cumin. Stir, but don't disturb the beans---let them stay at the bottom of the pot, closest to the heating element.
3. Cover and cook on high for 9 hours. Yup. High. For 9 hours. It took a crazy long time for the beans to soften, but they did. If you are using beans you soaked overnight, canned beans, or pre-cooked beans, you can cook on low for 6-8 hours, or on high for 4-5 hours.
4. If you'd like to thicken the broth (I did this), you can use your immersible blender (I love that thing) to blend a bit of the beans and chicken. If you don't have one, scoop out 2 cups of the soup and carefully blend in your traditional blender. Stir the mixture back into the crockpot.

## Grid

```yaml
notes:
  - You need a 4-quart or larger crock pot.
  - "Quick soak (if you don't have hard water or live at high altitude): pour boiling water over the dry beans and let sit 2 hours."
  - Dry beans took 9 hours on high to soften. With soaked, canned, or precooked beans, cook on low 6–8 hours or high 4–5 hours.
  - No immersion blender? Blend 2 cups of the soup in a regular blender and stir it back in.
parts:
  - ingredients:
      - beans: 2 (8 oz) cans black beans, drained and rinsed, or 1 cup dry
      - chicken: 1 lb frozen chicken
      - broth: 4 cups chicken broth
      - salsa: 1 (16 oz) jar prepared salsa
      - corn: 1 cup frozen corn
      - cumin: 1 1/2 tsp cumin
      - sour_cream: Sour cream
      - cheddar: Shredded cheddar cheese
      - avocado: Avocado slices
      - cilantro: Cilantro
    steps:
      - id: soak
        do: If dry, soak overnight in water to cover by 2 inches; drain and rinse
        with: [beans]
      - id: combine
        do: Put in the crock pot; stir, leaving the beans at the bottom
        with: [soak, chicken, broth, salsa, corn, cumin]
      - id: cook
        do: Cover; cook on high 9 hours
        with: [combine]
      - id: thicken
        do: To thicken, blend some of the beans and chicken with an immersion blender
        with: [cook]
      - do: Serve topped with
        with: [thicken, sour_cream, cheddar, avocado, cilantro]
```

---

Subcategory: Beans and Legumes
Tags: chicken, slow-cooker, savory, warm
