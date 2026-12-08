from itertools import product


def evaluate(steps: list[str]) -> int:
  result = 0
  for i in steps:
    if i.startswith("/"):
      result //= int(i[1:])
    elif i.startswith("*"):
      result *= int(i[1:])
    elif i.find("->") != -1:
      result = int(str(result).replace(i[0], i[3]))
    elif i == "bksp":
      if result > 9:
        result = int(str(result)[:-1])
      else:
        result = 0
    elif i == "oct":
      result = int(str(oct(result))[2:])
    else:
      result = int(str(result) + i)
  return result


def main():
  numbers = set()
  with open("input.txt", "r") as file:
    line = [item[1:-1] for item in file.readline().strip().split(" ")]
    # print(line)

  for r in range(1, 4):
    for combo in product(line, repeat=r):
      c = list(combo)
      numbers.add(evaluate(c))
  print(sum(numbers))


if __name__ == "__main__":
  main()
