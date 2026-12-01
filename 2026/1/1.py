def main():
  numbers = {}
  with open("input.txt", "r") as file:
    for line in file:
      n = int(line.strip())
      numbers[n] = numbers.get(n, 0) + 1

  sorted_numbers = sorted(numbers.items(), key=lambda x: x[1], reverse=True)
  print(sorted_numbers[0][0] * sorted_numbers[1][0] * sorted_numbers[2][0])


if __name__ == "__main__":
  main()
