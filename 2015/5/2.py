def check_repeated_pair(text):
  for i in range(len(text) - 1):
    pair = text[i:i+2]

    # Search for the same pair, starting after the first pair
    if text.find(pair, i + 2) != -1:
      return True

  return False


def check_two(text):
  i = 0
  mirror = False

  while i < (len(text) - 2) and not mirror:
    if text[i] == text[i+2]:
      mirror = True
    i += 1
  return mirror


def main():
  nice = 0
  with open("input.txt", "r") as file:
    for line in file:
      line_stripped = line.strip()
      if (check_repeated_pair(line_stripped) and check_two(line_stripped)):
        print(line_stripped, "nice")
        nice += 1
      else:
        print(line_stripped, "naughty")

  print(nice)


if __name__ == "__main__":
  main()
