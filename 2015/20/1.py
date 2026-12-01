def calc(house):
  total = 0
  for i in range(1, int(house ** 0.5) + 1):
    if house % i == 0:
      # We found a divisor!
      total += i * 10
      if i != house // i:
        total += (house // i) * 10
  return total


def main():
  # print(calc(1000000))
  target = 33100000
  house = 1
  while True:
    # print("House", house)
    presents = calc(house)
    # print(presents, end="\n\n")
    if presents >= target:
      break
    house += 1
  print(house)


if __name__ == "__main__":
  main()
