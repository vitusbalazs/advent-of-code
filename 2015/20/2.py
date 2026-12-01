def calc(house):
  total = 0
  for i in range(1, int(house ** 0.5) + 1):
    if house % i == 0:
      # We found a divisor!
      if house // i <= 50:
        total += i * 11
      if i != house // i and i <= 50:
        total += (house // i) * 11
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
