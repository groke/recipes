# Carne Asada

**Cuisine:** Mexican · **Serves:** 14 · **Prep:** 30 min · **Cook:** 2 hr · **Total:** 2 hr 30 min

## Ingredients

- 3 lbs flank steak
- 1 cup avocado oil
- 2 cups lime juice
- 1 cup fresh cilantro, OR 1/2 cup dried cilantro
- 1/3 cup garlic, minced (OR on head of garlic)
- 2 T cumin
- 1 T chili powder
- 1 T salt

## Directions

1. Except for the beef, whisk all ingredients together in a medium mixing bowl. Then add the beef, pressing the meat down so it is submerged. If needed add water and/or more avocado oil until the meat is completely under the marinade.
2. Cover the bowl with press-and-seal wrap.
3. Refrigerate between 2 and 20 hours.
4. Grill steak on medium-high heat, 5 to 7 minutes on each side. Discard leftover marinade.
5. Allow steak to rest on a cutting board for 10 minutes.
6. Slice steak thinly and at a angle across the grain of the meat.
7. Serve immediately in your favorite Mexican meal.
8. Refrigerate leftovers in an airtight container for up to 7 days after cooking or freeze for up to 3 months.

## Grid

```yaml
notes:
  - Serve right away in your favorite Mexican meal.
  - Refrigerate leftovers airtight up to 7 days, or freeze up to 3 months.
parts:
  - ingredients:
      - oil: 1 cup avocado oil
      - lime: 2 cups lime juice
      - cilantro: 1 cup fresh cilantro (or 1/2 cup dried)
      - garlic: 1/3 cup minced garlic (or 1 head)
      - cumin: 2 Tbsp cumin
      - chili: 1 Tbsp chili powder
      - salt: 1 Tbsp salt
      - steak: 3 lbs flank steak
    steps:
      - id: marinade
        do: Whisk together in a medium bowl
        with: [oil, lime, cilantro, garlic, cumin, chili, salt]
      - id: marinate
        do: Add; press under the marinade (top up with water or oil if needed); cover, refrigerate 2–20 hours
        with: [marinade, steak]
      - id: grill
        do: Grill on medium-high 5–7 min per side; discard marinade
        with: [marinate]
      - do: Rest 10 min; slice thinly at an angle across the grain
        with: [grill]
```

---

Subcategory: Tacos, Burritos and Enchiladas
Tags: beef, grill, savory, warm, make-ahead
