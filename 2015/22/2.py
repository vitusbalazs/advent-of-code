import heapq

SPELLS = {
    "Magic Missile": 53,
    "Drain": 73,
    "Shield": 113,
    "Poison": 173,
    "Recharge": 229
}


def apply_effects(state):
  player_hp, mana, boss_hp, shield, poison, recharge = state

  if poison > 0:
    boss_hp -= 3
    poison -= 1

  if recharge > 0:
    mana += 101
    recharge -= 1

  if shield > 0:
    shield -= 1

  return player_hp, mana, boss_hp, shield, poison, recharge


def solve(boss_hp, boss_damage):
  start = (50, 500, boss_hp, 0, 0, 0)

  queue = [(0, start)]
  visited = {}

  while queue:
    spent, state = heapq.heappop(queue)

    if state in visited and visited[state] <= spent:
      continue

    visited[state] = spent

    if state[2] <= 0:
      return spent

    # PLAYER TURN: hard mode penalty
    player_hp, mana, boss_hp, shield, poison, recharge = state

    player_hp -= 1

    if player_hp <= 0:
      continue

    state = (player_hp, mana, boss_hp, shield, poison, recharge)

    # Apply effects
    state = apply_effects(state)

    player_hp, mana, boss_hp, shield, poison, recharge = state

    if boss_hp <= 0:
      return spent

    # Try every possible spell
    for spell, cost in SPELLS.items():

      if mana < cost:
        continue

      # Cannot cast an already active effect
      if spell == "Shield" and shield > 0:
        continue
      if spell == "Poison" and poison > 0:
        continue
      if spell == "Recharge" and recharge > 0:
        continue

      # Pay for spell
      new_mana = mana - cost
      new_spent = spent + cost

      new_hp = player_hp
      new_boss_hp = boss_hp
      new_shield = shield
      new_poison = poison
      new_recharge = recharge

      # Apply spell
      if spell == "Magic Missile":
        new_boss_hp -= 4

      elif spell == "Drain":
        new_boss_hp -= 2
        new_hp += 2

      elif spell == "Shield":
        new_shield = 6

      elif spell == "Poison":
        new_poison = 6

      elif spell == "Recharge":
        new_recharge = 5

      # Boss already dead?
      if new_boss_hp <= 0:
        new_state = (
            new_hp, new_mana, new_boss_hp,
            new_shield, new_poison, new_recharge
        )
        heapq.heappush(queue, (new_spent, new_state))
        continue

      # BOSS TURN: apply effects
      boss_state = apply_effects((
          new_hp, new_mana, new_boss_hp,
          new_shield, new_poison, new_recharge
      ))

      new_hp, new_mana, new_boss_hp, new_shield, new_poison, new_recharge = boss_state

      if new_boss_hp <= 0:
        heapq.heappush(queue, (new_spent, boss_state))
        continue

      # Boss attacks
      armor = 7 if new_shield > 0 else 0
      new_hp -= max(1, boss_damage - armor)

      if new_hp <= 0:
        continue

      # Next player turn
      new_state = (
          new_hp, new_mana, new_boss_hp,
          new_shield, new_poison, new_recharge
      )

      heapq.heappush(queue, (new_spent, new_state))

  return None


def main():
  with open("input.txt") as file:
    lines = file.readlines()

  boss_hp = int(lines[0].split(": ")[1])
  boss_damage = int(lines[1].split(": ")[1])

  print(solve(boss_hp, boss_damage))


if __name__ == "__main__":
  main()
