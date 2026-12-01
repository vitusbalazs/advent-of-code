def alg(numbers, index, current_sum, target, combination):
  if current_sum == target:
    print(combination)
    return 1

  if current_sum > target or index >= len(numbers):
    return 0

  combination.append(numbers[index])
  count = alg(numbers, index + 1, current_sum +
              numbers[index], target, combination)
  combination.pop()

  count += alg(numbers, index + 1, current_sum, target, combination)

  return count


def main():
  numbers = []
  with open("input.txt", "r") as file:
    for line in file:
      line = int(line.strip())
      numbers.append(line)

  count = alg(numbers, 0, 0, 150, [])
  print(count)


if __name__ == "__main__":
  main()
