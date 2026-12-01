def calc_score(ingredients, amounts, max_score):
  total_capacity = 0
  total_durability = 0
  total_flavor = 0
  total_texture = 0
  total_calories = 0

  for index, (name, properties) in enumerate(ingredients.items()):
    amount = amounts[index]

    total_capacity += amount * properties[0]
    total_durability += amount * properties[1]
    total_flavor += amount * properties[2]
    total_texture += amount * properties[3]
    total_calories += amount * properties[4]

    # print(total_capacity, total_durability, total_flavor, total_texture)

  if total_capacity < 0:
    total_capacity = 0
  if total_durability < 0:
    total_durability = 0
  if total_flavor < 0:
    total_flavor = 0
  if total_texture < 0:
    total_texture = 0
  if total_calories < 0:
    total_calories = 0

  # print(name, amount, properties)
  # print(total_capacity * total_durability * total_flavor * total_texture)
  score = total_capacity * total_durability * total_flavor * total_texture
  if total_calories == 500:
    return score > max_score and score or max_score
  else:
    return max_score


def assign(ingredients, index, remaining, amounts, max_score):
  if index == len(ingredients) - 1:
    amounts[index] = remaining
    score = calc_score(ingredients, amounts, max_score)
    return max(max_score, score)
  else:
    for i in range(remaining + 1):
      # print("ASSIGN", i, "to", list(ingredients.keys())[index])
      amounts[index] = i
      score = assign(
          ingredients,
          index + 1,
          remaining - i,
          amounts,
          max_score
      )
      max_score = max(max_score, score)
    return max_score


def main():
  ingredients = {}
  with open("input.txt", "r") as file:
    for line in file:
      line = line.strip().split(" ")
      name = line[0].split(":")[0]
      capacity = int(line[2].split(",")[0])
      durability = int(line[4].split(",")[0])
      flavor = int(line[6].split(",")[0])
      texture = int(line[8].split(",")[0])
      calories = int(line[10])

      ingredients[name] = [capacity, durability, flavor, texture, calories]

  max_score = 0
  max_score = assign(ingredients, 0, 100, [
                     0 for _ in range(len(ingredients))], max_score)

  print(max_score)


if __name__ == "__main__":
  main()
