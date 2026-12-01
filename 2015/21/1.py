from itertools import combinations

debug = False


def fight(player, boss):
  play = "player"
  while player[0] > 0 and boss[0] > 0:
    if play == "player":
      play = "boss"
      boss[0] -= max(1, player[1] - boss[2])
    else:
      player[0] -= max(1, boss[1] - player[2])
      play = "player"

  return player[0] > 0


def main():
  weapons = [
      ["Dagger", 8, 4, 0],
      ["Shortsword", 10, 5, 0],
      ["Warhammer", 25, 6, 0],
      ["Longsword", 40, 7, 0],
      ["Greataxe", 74, 8, 0]
  ]
  armors = [
      ["No armor", 0, 0, 0],
      ["Leather", 13, 0, 1],
      ["Chainmail", 31, 0, 2],
      ["Splintmail", 53, 0, 3],
      ["Bandedmail", 75, 0, 4],
      ["Platemail", 102, 0, 5]
  ]
  rings = [
      ["Damage +1", 25, 1, 0],
      ["Damage +2", 50, 2, 0],
      ["Damage +3", 100, 3, 0],
      ["Defense +1", 20, 0, 1],
      ["Defense +2", 40, 0, 2],
      ["Defense +3", 80, 0, 3]
  ]

  ring_combinations = [[]]
  for amount in range(1, 3):
    ring_combinations.extend(combinations(rings, amount))
  ring_combinations = [list(combo) for combo in ring_combinations]

  with open("input.txt", "r") as file:
    lines = file.readlines()
    for i in range(len(lines)):
      lines[i] = int(lines[i].strip().split(": ")[1])

  smallest_cost = -1

  for i in weapons:
    for j in armors:
      for k in ring_combinations:
        debug and print("Using weapon", i[0])
        debug and print("Using armor", j[0])
        total_damage = 0
        total_armor = 0

        total_damage += i[2]
        total_armor += j[3]

        for l in k:
          debug and print("Using ring", l[0])
          total_damage += l[2]
          total_armor += l[3]

        won = fight([100, total_damage, total_armor],
                    [lines[0], lines[1], lines[2]])
        if won:
          cost = i[1] + j[1]
          for l in k:
            cost += l[1]
          if smallest_cost == -1:
            smallest_cost = cost
          elif cost < smallest_cost:
            smallest_cost = cost

        debug and print(100, total_damage, total_armor)
        debug and print()

  print(smallest_cost)


if __name__ == "__main__":
  main()
