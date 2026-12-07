# Peanut Butter Balls

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 jar (18 oz.) peanut butter
- 1 lb. box confectioners' sugar
- 2 sticks butter (softened)

## Directions

1. Mix until creamy, roll in balls. Chill for 1 hour. Dip in melted chocolate (1 pound) and place on wax paper and let sit until firm.

## Grid

```yaml
parts:
  - ingredients:
      - peanut_butter: 1 jar (18 oz) peanut butter
      - sugar: 1 lb box confectioners' sugar
      - butter: 2 sticks butter, softened
      - chocolate: 1 lb chocolate
    steps:
      - id: mix
        do: Mix until creamy
        with: [peanut_butter, sugar, butter]
      - id: roll
        do: Roll into balls; chill 1 hr
        with: [mix]
      - id: melt
        do: Melt
        with: [chocolate]
      - do: Dip; place on wax paper until firm
        with: [roll, melt]
```

---

Subcategory: Candies
Tags: vegetarian, sweet, cold
