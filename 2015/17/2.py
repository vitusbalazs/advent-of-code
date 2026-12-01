def alg(numbers, index, current_sum, target, combination):
  if current_sum == target:
    print(combination)
    return [len(combination)]

  if current_sum > target or index >= len(numbers):
    return []

  combination.append(numbers[index])
  count = alg(numbers, index + 1, current_sum +
              numbers[index], target, combination)
  combination.pop()

  count.extend(alg(numbers, index + 1, current_sum, target, combination))

  return count


def main():
  numbers = []
  with open("input.txt", "r") as file:
    for line in file:
      line = int(line.strip())
      numbers.append(line)

  count = alg(numbers, 0, 0, 150, [])
  minn = min(count)
  minn_count = count.count(minn)
  print(count, minn, minn_count)


if __name__ == "__main__":
  main()
