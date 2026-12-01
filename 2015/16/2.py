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
      good = True
      for i in [2, 4, 6]:
        if line[i] in ["cats", "trees"]:
          if check[line[i]] >= int(line[i+1]):
            good = False
        elif line[i] in ["pomeranians", "goldfish"]:
          if check[line[i]] <= int(line[i+1]):
            good = False
        else:
          if check[line[i]] != int(line[i+1]):
            good = False
      if good:
        print(line[0], line[1])


if __name__ == "__main__":
  main()
