def main():
  with open("input.txt", "r") as file:
    line = file.readline().strip()

  letters = "roygbv"
  distances = {}
  for i in range(len(letters)):
    for j in range(len(letters)):
      distance = (j - i) % 6 or 6
      distances[f"{letters[i]}{letters[j]}"] = distance

  total_distance = distances[f"r{line[0]}"]
  for i in range(len(line) - 1):
    total_distance += distances[f"{line[i]}{line[i+1]}"]

  print(total_distance)


if __name__ == "__main__":
  main()
