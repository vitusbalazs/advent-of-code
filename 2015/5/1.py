def check_vowels(text):
  vowels = "aeiou"
  return sum(1 for char in text if char in vowels) >= 3


def check_twice(text):
  i = 0
  twice = False
  while i < (len(text) - 1) and not twice:
    if text[i] == text[i+1]:
      twice = True
    i += 1
  return twice


def check_contains(text):
  return ("ab" in text or "cd" in text or "pq" in text or "xy" in text)


def main():
  nice = 0
  with open("input.txt", "r") as file:
    for line in file:
      line_stripped = line.strip()
      if (check_vowels(line_stripped) and check_twice(line_stripped) and not check_contains(line_stripped)):
        print(line_stripped, "nice")
        nice += 1
      else:
        print(line_stripped, "naughty")

  print(nice)


if __name__ == "__main__":
  main()
