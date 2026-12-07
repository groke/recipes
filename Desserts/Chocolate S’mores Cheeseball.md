# Chocolate S’mores Cheeseball

![Chocolate S’mores Cheeseball](<Chocolate S’mores Cheeseball.jpg>)

**Serves:** 12 · **Prep:** 15 min · **Cook:** 1 hr 45 min · **Total:** 2 hr

**Source:** <https://www.crazyforcrust.com/chocolate-smores-cheeseball-recipe/>

## Ingredients

- 8 ounces cream cheese room temperature
- 1/3 cup marshmallow fluff
- 1 ounce semi-sweet baking chocolate
- 1 teaspoon vanilla extract
- 1/4 teaspoon salt
- 1/2 cup powdered sugar
- 1/2 cup mini chocolate chips
- 1/2 cup mini marshmallows

## Directions

1. Beat cream cheese and marshmallow fluff until smooth.
2. Melt 1 ounce of semi-sweet baking chocolate in a microwave safe bowl on 50% power in 30 second increments, stirring between each, until melted and smooth. Beat into cream cheese mixture, then add vanilla, salt, and powdered sugar. Mix until smooth. Stir in chocolate chips and marshmallows.
3. Line a small bowl with plastic wrap (cereal bowl size). Transfer cheese ball mixture to the bowl and pack to compress, then wrap in plastic. This will form the “ball” shape. Chill at least 1-2 hours before continuing.
4. Spread remaining 3 oz of chocolate chips out across a cutting board. Remove the cheese ball from the refrigerator. Remove plastic and place cheeseball on chocolate pieces. Roll and press the chocolate into the cheeseball, using your hands to form a ball shape.
5. Serve immediately with graham crackers, or wrap well and chill for up to 24 hours. (Is best served after it’s sat at room temp for about 30 minutes.)

## Grid

```yaml
notes:
  - Best after it sits at room temperature for about 30 minutes.
  - You can wrap it well and chill it for up to 24 hours before serving.
parts:
  - ingredients:
      - cream_cheese: 8 oz cream cheese, room temperature
      - fluff: 1/3 cup marshmallow fluff
      - chocolate: 1 oz semi-sweet baking chocolate
      - vanilla: 1 tsp vanilla extract
      - salt: 1/4 tsp salt
      - powdered_sugar: 1/2 cup powdered sugar
      - chips: 1/2 cup mini chocolate chips
      - marshmallows: 1/2 cup mini marshmallows
      - coating: 3 oz chocolate chips
      - grahams: Graham crackers
    steps:
      - id: beat
        do: Beat until smooth
        with: [cream_cheese, fluff]
      - id: melt
        do: Microwave at 50% power in 30-sec bursts, stirring, until smooth
        with: [chocolate]
      - id: mix
        do: Beat in the chocolate, then the rest; mix until smooth
        with: [beat, melt, vanilla, salt, powdered_sugar]
      - id: stir
        do: Stir in
        with: [mix, chips, marshmallows]
      - id: shape
        do: Pack into a cereal bowl lined with plastic wrap; wrap; chill 1–2 hours
        with: [stir]
      - do: Unwrap; roll in the chips spread on a cutting board, pressing them on and shaping a ball; serve with graham crackers
        with: [shape, coating, grahams]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, no-cook, sweet, cold, make-ahead
