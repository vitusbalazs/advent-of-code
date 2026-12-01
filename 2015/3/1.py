def main():
  visited = []
  x, y = 0, 0

  with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

  for i in content:
    if i == "^":
      x -= 1
    elif i == "<":
      y -= 1
    elif i == ">":
      y += 1
    else:
      x += 1

    if ((x, y) not in visited):
      visited.append((x, y))

  print(len(visited))


if __name__ == "__main__":
  main()
