def main():
  r = {}
  rest = {}
  fly = {}
  distance = {}
  points = {}

  with open("input.txt", "r") as file:
    for line in file:
      line = line.strip().split(" ")
      data = [line[3], line[6], line[13]]
      data = list(map(int, data))
      r[line[0]] = data

      rest[line[0]] = 0
      fly[line[0]] = data[1]
      distance[line[0]] = 0
      points[line[0]] = 0

  for _ in range(2503):
    for i in r:
      if rest[i]:
        print(i, "is resting:", rest[i])
        rest[i] -= 1
        if rest[i] == 0:
          print(i, "will fly next...")
          fly[i] = r[i][1]
      elif fly[i]:
        print(i, "is flying:", fly[i])
        fly[i] -= 1
        distance[i] += r[i][0]
        if fly[i] == 0:
          print(i, "will rest next...")
          rest[i] = r[i][2]

    maxi = ['', -1]
    for i in distance:
      if distance[i] > maxi[1]:
        maxi = [i, distance[i]]
    points[maxi[0]] += 1

  print(points)


if __name__ == "__main__":
  main()
