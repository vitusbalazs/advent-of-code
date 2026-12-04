debug = False


def get_instructions(b):
  for k in range(1, len(b) + 1):
    groups = [[] for _ in range(k)]
    for i, char in enumerate(b):
      groups[i % k].append(char)
    debug and print(k, groups)

    correct = True
    for i in groups:
      unique = list(set(i) - {"?"})
      if len(unique) > 1:
        correct = False
        break
    if correct:
      debug and print()
      return k


def main():
  barcodes = []
  with open("input.txt", "r") as file:
    for line in file:
      line = line.strip()
      barcodes.append(line)

  total = 0
  for b in barcodes:
    total += get_instructions(b)
  print(total)


if __name__ == "__main__":
  main()
