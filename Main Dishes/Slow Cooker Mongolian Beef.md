# Slow Cooker Mongolian Beef

at-home takeout

**Cuisine:** Asian · **Serves:** 8 · **Prep:** 15 min · **Cook:** 4 hr · **Total:** 4 hr 15 min

## Ingredients

- 1 1/2 lbs flank steak
- 1/4 cup corn starch
- 2 Tbsp olive oil
- 1/2 tsp garlic minced
- 3/4 cup soy sauce
- 3/4 cup water
- 1/2 cup brown sugar
- 1 cup carrots grated
- green onions for garnish

## Directions

1. Cut flank steak into horizontal thin strips at a top-to-bottom diagonal (just like carne asada), bite sized. Coat the strips in corn starch.
2. To the slow cooker, add olive oil, garlic, soy sauce, water, brown sugar, and carrots to slow cooker. Stir. Add coated steak pieces and stir again.
3. Cover. Cook on high for 2-3 hours OR on low for 4-5 hours until cooked thoroughly and tender. Serve over rice and garnish with green onions.

## Grid

```yaml
parts:
  - ingredients:
      - steak: 1 1/2 lbs flank steak
      - cornstarch: 1/4 cup corn starch
      - oil: 2 Tbsp olive oil
      - garlic: 1/2 tsp garlic, minced
      - soy: 3/4 cup soy sauce
      - water: 3/4 cup water
      - brown_sugar: 1/2 cup brown sugar
      - carrots: 1 cup carrots, grated
      - rice: Rice
      - green_onions: Green onions
    steps:
      - id: coat
        do: Cut into thin, bite-size diagonal strips; coat
        with: [steak, cornstarch]
      - id: sauce
        do: Stir together in the slow cooker
        with: [oil, garlic, soy, water, brown_sugar, carrots]
      - id: cook
        do: Stir in; cover, cook high 2–3 hr or low 4–5 hr until tender
        with: [coat, sauce]
      - do: Serve over rice; garnish
        with: [cook, rice, green_onions]
```

---

Subcategory: Meat - Other
Tags: beef, slow-cooker, sweet, savory, warm
