# Oven BBQ Meat

Goes great with coleslaw,or green salad, and oven fries, mashed potatoes, or augratin potatoes.

**Serves:** 6 · **Prep:** 5 min · **Cook:** 1 hr 10 min · **Total:** 1 hr 15 min

## Ingredients

- 3 pounds desired cuts of chicken pork, or beef
- your favorite BBQ sauce (we like K.C. Masterpiece honey flavored)

## Directions

1. In a 9x13 pan, place meat in a single layer. Add BBQ sauce to half the depth of the meat. Cover with aluminum foil. (For easy clean up, line pan before adding meat, too.)
2. For boneless meat, bake at 325 for 1 hour.
3. For bone-on meat, bake at 350 for 1 ¼ hour.

## Grid

```yaml
setup:
  - Preheat oven to 325°F for boneless meat or 350°F for bone-in
notes:
  - For easy clean-up, line the pan before adding the meat.
  - We like K.C. Masterpiece honey-flavored BBQ sauce.
parts:
  - ingredients:
      - meat: 3 lbs chicken, pork, or beef
      - sauce: Your favorite BBQ sauce
    steps:
      - id: arrange
        do: Place in a single layer in a 9x13 pan
        with: [meat]
      - id: sauce_on
        do: Add to half the depth of the meat; cover with foil
        with: [arrange, sauce]
      - do: Bake boneless 325°F 1 hr, bone-in 350°F 1 1/4 hr
        with: [sauce_on]
```

---

Subcategory: Meat - Other
Tags: chicken, beef, pork, oven, sweet, savory, warm
