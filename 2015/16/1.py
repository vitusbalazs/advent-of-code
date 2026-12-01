def main():
  check = {
      "children": 3,
      "cats": 7,
      "samoyeds": 2,
      "pomeranians": 3,
      "akitas": 0,
      "vizslas": 0,
      "goldfish": 5,
      "trees": 3,
      "cars": 2,
      "perfumes": 1
  }

  with open("input.txt", "r") as file:
    for line in file:
      line = line.strip().replace(":", "").replace(",", "").split(" ")
      # print(line)
      if check[line[2]] == int(line[3]) and check[line[4]] == int(line[5]) and check[line[6]] == int(line[7]):
        print(line[0], line[1])


if __name__ == "__main__":
  main()
