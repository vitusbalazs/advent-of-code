def main():
  with open("input.txt", "r") as file:
    line = file.readline().strip()

  letters = "roygbv"
  distances = {}
  for i in range(len(letters)):
    for j in range(len(letters)):
      distance = (j - i) % 6 or 6
      distances[f"{letters[i]}{letters[j]}"] = distance

  # How many of each letter
  counts = {letter: line.count(letter) for letter in letters}

  # Starting stats
  total_distance = 0
  best_distance, best_letter = 0, ""
  current = "r"

  # While there are still letters in the instruction
  while sum(counts[i] for i in counts) > 0:
    # Check furthest letter from the list
    for letter in counts:
      if counts[letter] > 0:
        distance = distances[f"{current}{letter}"]
        # Store furthest
        if distance > best_distance:
          best_distance = distance
          best_letter = letter
    total_distance += best_distance
    current = best_letter
    best_distance = 0
    best_letter = ""
    counts[current] -= 1

  print(total_distance)


if __name__ == "__main__":
  main()
