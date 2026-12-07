# Restaurant Style Beef Shawarma (Pressure Cooker)

![Restaurant Style Beef Shawarma (Pressure Cooker)](<Restaurant Style Beef Shawarma (Pressure Cooker).jpg>)

**Serves:** 8 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

**Source:** <http://littlespicejar.com/beef-shawarma/>

## Ingredients

- 2.5 pound beef chuck (trimmed of excess fat)
- 4-5 clove garlic
- 3 tablespoons homemade shawarma seasoning
- 1/2 teaspoon salt
- 4 tablespoons white vinegar divided
- 2 tablespoons olive oil divided
- 1 cup beef broth
- 8 pitas
- 1 clove garlic crushed
- 1/4 cup Mayonnaise
- 2 tomatoes sliced thin
- 1 onion sliced (optional)
- Pickles Sliced lengthwise (optional)

## Directions

1. Take the beef chuck roast and using a small paring knife, made 4-5 small ‘x’ marks into the meat. Take the garlic cloves and insert one into each of the ‘x’ marks pushing them in as deep as it’ll go.
2. Combine the shawarma seasoning, salt, 2 tablespoons of vinegar, and 1 tablespoon of olive oil in a small bowl. Massage this paste onto the meat evenly on all sides. Cover and refrigerate for at least 8 hours and ideally for 24 hours.
3. When you’re ready to cook, add the remaining tablespoon of oil to the instant pot on the sauté setting or in a regular pressure cooker. Sear the meat for about 6-8 minutes turning as require to brown all sides. Add the beef broth and the remaining 2 tablespoons of vinegar to the instant pot. Cover and hit the ‘beef/stew’ button and let cook for 60-65 minutes depending on the thickness of the meat (mine took exactly 65 minutes). Allow the pressure to release naturally or turn to the ‘vent’ setting if you’re impatient like me.
4. Shred the meat using two forks. If you don’t want to crisp up the outside, let the meat rest for 10 minutes in the juices. If you want it crisp, preheat the broiler and spray a baking sheet with nonstick spray. Add the shredded meat in a single layer to the baking sheet drizzle in 1/4 cup of the juices and place under the broiler for 5-7 minutes keeping any eye on it and tossing with tongs after 2-3 minutes. The idea it to crisp *just* the outside.
5. Blend mayo and garlic to make sauce.
6. Serve on Pita with sauce and sliced tomatoes, onion and pickles.
7. NOTES:
8. Round bottom roast would be a good substitute for chuck roast.
9. Freeze the leftover meat in zip top bags or make bowls out of them!
10. This would also work in the slow cooker. I would sear the meat in a deep skillet and then pop it all into a slow cooker on the low setting for 6-8 hours or until the meat shreds easily with two forks. You could make it on high as well but the meat probably won’t be as tender.

## Grid

```yaml
notes:
  - "For crisp edges: preheat the broiler, spread the shredded meat on a sprayed baking sheet, drizzle with 1/4 cup of the juices, and broil 5–7 min, tossing after 2–3 min."
  - Round bottom roast is a good substitute for chuck roast.
  - Freeze leftover meat in zip-top bags, or make bowls with it.
  - "Slow cooker: sear the meat in a deep skillet, then cook on low 6–8 hr until it shreds easily (high works but is less tender)."
parts:
  - title: Beef
    id: beef
    ingredients:
      - seasoning: 3 Tbsp homemade shawarma seasoning
      - salt: 1/2 tsp salt
      - vinegar: 2 Tbsp white vinegar
      - oil: 1 Tbsp olive oil
      - chuck: 2.5 lbs beef chuck, trimmed of excess fat
      - garlic: 4–5 cloves garlic
      - sear_oil: Rest of the olive oil (1 Tbsp)
      - broth: 1 cup beef broth
      - vinegar_rest: Rest of the vinegar (2 Tbsp)
    steps:
      - id: paste
        do: Combine in a small bowl
        with: [seasoning, salt, vinegar, oil]
      - id: stud
        do: Cut 4–5 small x's; push a garlic clove deep into each
        with: [chuck, garlic]
      - id: marinate
        do: Massage paste onto all sides; cover, refrigerate 8–24 hr
        with: [stud, paste]
      - id: sear
        do: Sear in pressure cooker on sauté, 6–8 min, turning to brown all sides
        with: [marinate, sear_oil]
      - id: pressure
        do: Add; cook on beef/stew setting 60–65 min; release pressure
        with: [sear, broth, vinegar_rest]
      - do: Shred with two forks; rest 10 min in the juices
        with: [pressure]
  - title: Shawarma
    ingredients:
      - mayo: 1/4 cup mayonnaise
      - crushed_garlic: 1 clove garlic, crushed
      - pitas: 8 pitas
      - tomatoes: 2 tomatoes, sliced thin
      - onion: 1 onion, sliced (optional)
      - pickles: Pickles, sliced lengthwise (optional)
    steps:
      - id: sauce
        do: Blend to make sauce
        with: [mayo, crushed_garlic]
      - do: Serve on pitas with sauce, tomatoes, onion and pickles
        with: [beef, pitas, sauce, tomatoes, onion, pickles]
```

---

Tags: beef, instant-pot, savory, warm, make-ahead
