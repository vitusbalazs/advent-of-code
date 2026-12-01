def main():
  with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)

  floor = 0
  i = 0
  while i < len(content) and floor >= 0:
    if content[i] == "(":
      floor += 1
    else:
      floor -= 1
    i += 1

  print(i)


if __name__ == "__main__":
  main()
