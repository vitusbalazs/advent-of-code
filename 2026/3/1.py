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
      # If it's a tree
      if forest[i][j] == "#":
        # Check how big of a max square size I need to check
        max_dist = min(len(forest) - (i + 1), len(forest[i]) - (j + 1))
        # Check every square size that is lower than or equal to that
        for k in range(1, max_dist + 1):
          if forest[i + k][j + k] == "#" and forest[i][j + k] == "#" and forest[i + k][j] == "#":
            squares += 1

  print(squares)


if __name__ == "__main__":
  main()
