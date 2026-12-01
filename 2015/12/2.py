import json

def solve(el):
  if isinstance(el, int):
    return el
  elif isinstance(el, str):
    return 0
  elif isinstance(el, list):
    summ2 = 0
    for i in el:
      summ2 += solve(i)
    return summ2
  elif isinstance(el, dict):
    summ2 = 0
    for i in el:
      if el[i] == "red":
        return 0
      summ2 += solve(el[i])
    return summ2

def main():
  with open("input.txt") as f:
    line = f.readline().strip()
  data = json.loads(line)

  print(solve(data))


if __name__ == "__main__":
  main()