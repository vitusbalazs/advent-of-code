def main():
  visited = []
  x1, y1, x2, y2 = 0, 0, 0, 0

  with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

  i = 0
  while i < len(content):
    if content[i] == "^":
      x1 -= 1
    elif content[i] == "<":
      y1 -= 1
    elif content[i] == ">":
      y1 += 1
    else:
      x1 += 1

    if ((x1, y1) not in visited):
      visited.append((x1, y1))

    i += 1

    if i < len(content):
      if content[i] == "^":
        x2 -= 1
      elif content[i] == "<":
        y2 -= 1
      elif content[i] == ">":
        y2 += 1
      else:
        x2 += 1

      if ((x2, y2) not in visited):
        visited.append((x2, y2))

      i += 1

  print(len(visited))


if __name__ == "__main__":
  main()
