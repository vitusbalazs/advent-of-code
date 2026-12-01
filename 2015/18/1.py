from copy import deepcopy


def new_state(current, states):
  hashtags = states.count("#")

  if current == "#":
    if hashtags == 2 or hashtags == 3:
      return "#"
    else:
      return "."
  else:
    if hashtags == 3:
      return "#"
    else:
      return "."


def main():
  grid = []
  with open("input.txt", "r") as file:
    for line in file:
      line = line.strip()
      grid.append(line)

  for _ in range(100):
    temp = [["." for _ in range(100)] for _ in range(100)]
    for i in range(len(temp)):
      for j in range(len(temp[i])):
        # Top-left corner
        if i == 0 and j == 0:
          temp[i][j] = new_state(
              grid[i][j], [grid[i][j+1], grid[i+1][j], grid[i+1][j+1]])

        # Bottom-right corner
        elif i == len(grid) - 1 and j == len(grid) - 1:
          temp[i][j] = new_state(
              grid[i][j], [grid[i][j-1], grid[i-1][j], grid[i-1][j-1]])

        # Top-right corner
        elif i == 0 and j == len(grid) - 1:
          temp[i][j] = new_state(
              grid[i][j], [grid[i][j-1], grid[i+1][j], grid[i+1][j-1]])

        # Bottom-left corner
        elif i == len(grid) - 1 and j == 0:
          temp[i][j] = new_state(
              grid[i][j], [grid[i][j+1], grid[i-1][j], grid[i-1][j+1]])

        # Top edge
        elif i == 0:
          temp[i][j] = new_state(
              grid[i][j], [grid[i][j-1], grid[i+1][j-1], grid[i+1][j],
                           grid[i+1][j+1], grid[i][j+1]])

        # Bottom edge
        elif i == len(grid) - 1:
          temp[i][j] = new_state(
              grid[i][j], [grid[i][j-1], grid[i-1][j-1], grid[i-1][j],
                           grid[i-1][j+1], grid[i][j+1]])

        # Left edge
        elif j == 0:
          temp[i][j] = new_state(
              grid[i][j], [grid[i-1][j], grid[i-1][j+1], grid[i][j+1],
                           grid[i+1][j+1], grid[i+1][j]])

        # Right edge
        elif j == len(grid) - 1:
          temp[i][j] = new_state(
              grid[i][j], [grid[i-1][j], grid[i-1][j-1], grid[i][j-1],
                           grid[i+1][j-1], grid[i+1][j]])

        # Middle cells (all 8 neighbors)
        else:
          temp[i][j] = new_state(
              grid[i][j], [grid[i-1][j-1], grid[i-1][j], grid[i-1][j+1],
                           grid[i][j-1], grid[i][j+1],
                           grid[i+1][j-1], grid[i+1][j], grid[i+1][j+1]])

    grid = deepcopy(temp)

  count = sum(row.count('#') for row in grid)

  print(count)


if __name__ == "__main__":
  main()
