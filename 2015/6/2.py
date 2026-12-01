def main():
  lights = [[0 for j in range(1000)] for i in range(1000)]

  with open("input.txt", "r") as file:
    for line in file:
      line_stripped = line.strip().split(" ")

      # print(line_stripped)
      if line_stripped[0] == "toggle":
        move = "toggle"
        x1, y1 = map(int, line_stripped[1].split(","))
        x2, y2 = map(int, line_stripped[3].split(","))
        # print(x1, y1, x2, y2)
      else:
        if line_stripped[1] == "on":
          move = "on"
        else:
          move = "off"
        x1, y1 = map(int, line_stripped[2].split(","))
        x2, y2 = map(int, line_stripped[4].split(","))
        # print(x1, y1, x2, y2)

      for i in range(x1, x2+1):
        for j in range(y1, y2+1):
          if move == "toggle":
            lights[i][j] += 2
          elif move == "on":
            lights[i][j] += 1
          else:
            lights[i][j] -= 1
            if lights[i][j] < 0:
              lights[i][j] = 0

    lit = 0
    for i in lights:
      for j in i:
        lit += j

    print(lit)


if __name__ == "__main__":
  main()
