# Taco Soup

**Cuisine:** Mexican · **Serves:** 8 · **Prep:** 20 min · **Cook:** 40 min · **Total:** 1 hr

## Ingredients

- 1 lb. ground beef
- 1 onion, diced
- 1 Tbsp minced garlic
- 2 cans black beans
- 2 cans corn
- 1 16 oz can tomato sauce
- 1 can diced tomatoes
- 1 can kidney beans
- 1 can red beans
- 1/3 to 1 whole can diced mild chilies
- 1 tsp chili powder
- 1 tsp onion powder
- 1 tsp garlic powder
- 1 tsp oregano
- 1 tsp cumin
- 1 tsp salt
- Optional: 1/2 packet of ranch dressing

## Directions

1. In a large soup pot, brown ground beef with fresh onion and minced garlic. Once cooked through added all other ingredients, stir well, and cook just to a boil. Serve.
2. Condiments/garnish:
3. Sour cream
4. fritos chips, prefer chili cheese flavor
5. Chopped fresh cilantro
6. guacamole
7. shredded cheddar cheese
8. salsa

## Grid

```yaml
parts:
  - ingredients:
      - beef: 1 lb ground beef
      - onion: 1 onion, diced
      - garlic: 1 Tbsp minced garlic
      - black_beans: 2 cans black beans
      - corn: 2 cans corn
      - tomato_sauce: 1 (16 oz) can tomato sauce
      - tomatoes: 1 can diced tomatoes
      - kidney_beans: 1 can kidney beans
      - red_beans: 1 can red beans
      - chilies: 1/3 to 1 can diced mild chilies
      - chili_powder: 1 tsp chili powder
      - onion_powder: 1 tsp onion powder
      - garlic_powder: 1 tsp garlic powder
      - oregano: 1 tsp oregano
      - cumin: 1 tsp cumin
      - salt: 1 tsp salt
      - ranch: 1/2 packet ranch dressing mix (optional)
      - sour_cream: Sour cream
      - fritos: Fritos (chili cheese flavor preferred)
      - cilantro: Chopped fresh cilantro
      - guacamole: Guacamole
      - cheddar: Shredded cheddar
      - salsa: Salsa
    steps:
      - id: brown
        do: Brown in a large soup pot until cooked through
        with: [beef, onion, garlic]
      - id: soup
        do: Add; stir well; bring just to a boil
        with: [brown, black_beans, corn, tomato_sauce, tomatoes, kidney_beans, red_beans, chilies, chili_powder, onion_powder, garlic_powder, oregano, cumin, salt, ranch]
      - do: Serve with toppings
        with: [soup, sour_cream, fritos, cilantro, guacamole, cheddar, salsa]
```

---

Subcategory: Beans and Legumes
Tags: beef, stovetop, quick, savory, warm
