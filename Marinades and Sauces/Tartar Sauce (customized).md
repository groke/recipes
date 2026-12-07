# Tartar Sauce (customized)

![Tartar Sauce (customized)](<Tartar Sauce (customized).jpg>)

Sauce

**Cuisine:** American · **Serves:** 8 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://www.epicurious.com/recipes/food/views/tartar-sauce-5891>

## Ingredients

- 1 cup mayonnaise
- 1/4 cup dill pickle minced
- 3 tablespoons green onion minced
- 1 tablespoon fresh parsley minced
- 2 teaspoons fresh lemon juice
- 1 teaspoon Dijon mustard
- 1/2 teaspoon dried tarragon
- 1/2 teaspoon Worcestershire sauce

## Directions

1. Whisk all ingredients in medium bowl to blend. Season with salt and pepper. Cover; chill at least 1 hour and up to 2 days.

## Grid

```yaml
parts:
  - ingredients:
      - mayo: 1 cup mayonnaise
      - pickle: 1/4 cup dill pickle, minced
      - green_onion: 3 Tbsp green onion, minced
      - parsley: 1 Tbsp fresh parsley, minced
      - lemon: 2 tsp fresh lemon juice
      - mustard: 1 tsp Dijon mustard
      - tarragon: 1/2 tsp dried tarragon
      - worcestershire: 1/2 tsp Worcestershire sauce
      - salt_pepper: Salt and pepper
    steps:
      - id: whisk
        do: Whisk in a medium bowl
        with: [mayo, pickle, green_onion, parsley, lemon, mustard, tarragon, worcestershire]
      - do: Season; cover and chill 1 hr to 2 days
        with: [whisk, salt_pepper]
```

---

Subcategory: Sauce
Tags: vegetarian, no-cook, savory, make-ahead
