# Slow Cooker Carnitas

![Slow Cooker Carnitas](<Slow Cooker Carnitas.jpg>)

**Serves:** 1 · **Prep:** 30 min · **Cook:** 10 hr · **Total:** 10 hr

## Ingredients

- 2 pounds pork shoulder
- 1/2 cup freshly squeezed orange juice (about 1 large orange)
- 1/4 cup freshly squeezed lime juice (about 1 large lime)
- 7 cloves garlic (whole intact)
- 1/2 tablespoon kosher salt
- 1 tablespoon cumin
- 1/2 cup beef broth
- corn tortillas
- sour cream
- salsa

## Directions

1. Use a 6 quart slow cooker. In a small bowl, combine the salt and cumin. Rub mixture all over the pork, then plop into the slow cooker. Add whole garlic cloves. Squeeze on the citrus, and pour the beef broth evenly over the top.
2. Cook on low for 8-10 hours, or until the pork shreds quite easily with a fork. If your meat is still fully intact after 8 hours, remove and cut into chunks, then return to the crock and flip to high for about an hour or two.
3. Shred meat fully and serve on warmed corn tortillas with desired toppings.

## Grid

```yaml
notes:
  - If the meat is still fully intact after 8 hr, cut it into chunks, return it to the crock, and cook on high 1–2 hr more.
parts:
  - ingredients:
      - salt: 1/2 Tbsp kosher salt
      - cumin: 1 Tbsp cumin
      - pork: 2 lbs pork shoulder
      - garlic: 7 cloves garlic, whole
      - orange: 1/2 cup fresh orange juice (about 1 large orange)
      - lime: 1/4 cup fresh lime juice (about 1 large lime)
      - broth: 1/2 cup beef broth
      - tortillas: Corn tortillas, warmed
      - sour_cream: Sour cream
      - salsa: Salsa
    steps:
      - id: rub
        do: Combine in a small bowl
        with: [salt, cumin]
      - id: pork_rubbed
        do: Rub all over; put in a 6-qt slow cooker
        with: [pork, rub]
      - id: add
        do: Add garlic; squeeze on citrus; pour broth evenly over top
        with: [pork_rubbed, garlic, orange, lime, broth]
      - id: cook
        do: Cook on low 8–10 hr until pork shreds easily
        with: [add]
      - do: Shred fully; serve on tortillas with toppings
        with: [cook, tortillas, sour_cream, salsa]
```

---

Subcategory: Meat - Other
Tags: pork, slow-cooker, savory, warm
