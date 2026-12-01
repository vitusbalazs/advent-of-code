def main():
  with open("input.txt") as f:
    line = f.readline().strip()
  i = 0
  start = -1
  end = -1
  summ = 0

  while i < len(line):
    if (line[i] >= "0" and line[i] <= "9") or line[i] == "-":
      if start == -1:
        start = i
    else:
      if start != -1:
        end = i
        summ += int(line[start:end])
        start = -1
        end = -1
    i += 1

  print(summ)

if __name__ == "__main__":
  main()