# Prince Funeral Potatoes

**Serves:** 1 · **Prep:** 20 min · **Cook:** 1 hr 10 min · **Total:** 1 hr 30 min

## Ingredients

- 8 Large Potatoes
- 2 cup Sour cream
- 2 cup Cheddar cheese grated
- 1 can Cream of Chicken Soup
- 1/2 cup Butter melted
- 1/2 cup Green onion chopped

### Topping (Optional)

- 1 1/2 cup Corn Flakes
- 4 tablespoons Butter melted

## Directions

1. Boil potatoes until their skin is tender.
2. Cool slightly, peel and grate them into a large bowl.
3. Add the remaining ingredients and mix well.
4. May top with Corn flakes mixed with 4 tablespoons of meted butter.
5. Bake in 9x13 pan at 350 for 30-40 minutes
6. Optionally you can use 2lbs of frozen hash browns instead of fresh potatoes. Cook an extra 15 minutes

## Grid

```yaml
setup:
  - Preheat oven to 350°F
notes:
  - You can use 2 lbs frozen hash browns instead of fresh potatoes; bake 15 minutes longer.
parts:
  - ingredients:
      - potatoes: 8 large potatoes
      - sour_cream: 2 cups sour cream
      - cheddar: 2 cups grated cheddar
      - soup: 1 can cream of chicken soup
      - butter: 1/2 cup butter, melted
      - onion: 1/2 cup chopped green onion
      - corn_flakes: 1 1/2 cups corn flakes (optional topping)
      - butter_top: 4 Tbsp butter, melted (optional topping)
    steps:
      - id: boil
        do: Boil until skins are tender
        with: [potatoes]
      - id: grate
        do: Cool slightly; peel and grate into a large bowl
        with: [boil]
      - id: mix
        do: Add; mix well; spread in a 9x13 pan
        with: [grate, sour_cream, cheddar, soup, butter, onion]
      - id: topping
        do: Mix
        with: [corn_flakes, butter_top]
      - do: Sprinkle topping over (optional); bake 350°F 30–40 min
        with: [mix, topping]
```

---

Subcategory: Potatoes
Tags: oven, stovetop, savory, warm
