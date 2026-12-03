def check(forest, x1, y1, x2, y2, x3, y3, x4, y4):
  if not all(0 <= x < len(forest) and 0 <= y < len(forest[0]) for x, y in [(x1, y1), (x2, y2), (x3, y3), (x4, y4)]):
    return False
  return forest[x1][y1] == "#" and forest[x2][y2] == "#" and forest[x3][y3] == "#" and forest[x4][y4] == "#"


def main():
  forest = []
  with open("input.txt", "r") as file:
    for line in file:
      line = line.strip()
      forest.append(line)

  squares = 0
  # Iterate over each point in forest
  for i in range(len(forest)):
    for j in range(len(forest[i])):
      print(i, j)
      # If it's a tree
      if forest[i][j] == "#":
        for dx in range(1, len(forest)):
          for dy in range(-len(forest[0]) + 1, 1):
            x1, y1 = i, j
            x2, y2 = i + dx, j + dy
            x3, y3 = i - dy, j + dx
            x4, y4 = i + dx - dy, j + dx + dy
            if check(forest, x1, y1, x2, y2, x3, y3, x4, y4):
              squares += 1

  print(squares)


if __name__ == "__main__":
  main()
