def main():
  with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)

  par1 = content.count("(")
  par2 = content.count(")")

  print(par1-par2)


if __name__ == "__main__":
  main()
