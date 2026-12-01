def travel(cities, start, original, length, stops, visited, winners):
  if stops == len(cities):
    winners += [length]
    print("ENDPOINT", start, "FROM", original, "LENGTH", length, "STOPS", stops)
    return

  for i in cities[start]:
    if i[0] in visited:
      continue

    new_visited = visited + [i[0]]
    travel(cities, i[0], original, length + int(i[1]), stops + 1, new_visited, winners)

def main():
  cities = {}
  with open("input.txt") as f:
    for line in f:
      line = line.strip().split(" ")
      previous = []
      if line[0] in cities:
        previous = cities[line[0]]
      previous.append((line[2], line[4]))
      cities[line[0]] = previous

      previous = []
      if line[2] in cities:
        previous = cities[line[2]]
      previous.append((line[0], line[4]))
      cities[line[2]] = previous

  winners = []
  for i in cities:
    travel(cities, i, i, 0, 1, [i], winners)
  print(min(winners))


if __name__ == "__main__":
  main()