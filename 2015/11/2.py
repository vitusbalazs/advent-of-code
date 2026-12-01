DEBUG = False

def increment(numbers):
  numbers[7] += 1

  if numbers[7] > 122:
    numbers[7] = 97
    numbers[6] += 1

  if numbers[6] > 122:
      numbers[6] = 97
      numbers[5] += 1

  if numbers[5] > 122:
    numbers[5] = 97
    numbers[4] += 1

  if numbers[4] > 122:
      numbers[4] = 97
      numbers[3] += 1

  if numbers[3] > 122:
    numbers[3] = 97
    numbers[2] += 1

  if numbers[2] > 122:
      numbers[2] = 97
      numbers[1] += 1

  if numbers[1] > 122:
    numbers[1] = 97
    numbers[0] += 1

  return numbers

def check(numbers):
  i = 0
  gotcha = False
  while i < 6 and not gotcha:
    if numbers[i] + 1 == numbers[i+1] and numbers[i+1] + 1 == numbers[i+2]:
      gotcha = True
    i += 1

  DEBUG and print(gotcha and "JÓ 3 egymás után" or "ROSSZ 3 egymás után")
  if not gotcha:
    return False

  i = 0
  gotcha = False
  while i < 8 and not gotcha:
    if numbers[i] in [105, 108, 111]:
      gotcha = True
    i += 1

  DEBUG and print(gotcha and "ROSSZ i o l" or "JÓ i o l")
  if gotcha:
    return False

  i = 0
  gotcha1 = False
  gotcha2 = False
  while i < 7 and not (gotcha1 and gotcha2):
    if numbers[i] == numbers[i+1]:
      if gotcha1:
        gotcha2 = True
      else:
        gotcha1 = True
        i += 1
    i += 1

  DEBUG and print((gotcha1 and gotcha2) and "JÓ egymás után 2" or "ROSSZ egymás után 2")
  if not (gotcha1 and gotcha2):
    return False

  return True

def main():
  pw = "vzbxkghz"
  numbers = list(map(ord, pw))

  while not check(numbers):
    numbers = increment(numbers)

  increment(numbers)

  while not check(numbers):
      numbers = increment(numbers)

  print(''.join(list(map(chr, numbers))))

  DEBUG and print(check(list(map(ord, "abcbfghh"))))



if __name__ == "__main__":
  main()