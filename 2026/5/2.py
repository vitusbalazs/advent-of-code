from collections import deque


def evaluate(number, button):
  if button.startswith("/"):
    result = number // int(button[1:])
  elif button.startswith("*"):
    result = number * int(button[1:])
  elif button.find("->") != -1:
    result = int(str(number).replace(button[0], button[3]))
  elif button == "bksp":
    if number > 9:
      result = int(str(number)[:-1])
    else:
      result = 0
  elif button == "oct":
    result = int(str(oct(number))[2:])
  else:
    result = int(str(number) + button)
  return result if result <= 9999 else number


def neighbors(buttons, number):
  return [evaluate(number, button) for button in buttons]


def bfs(start, buttons):
  seen = {start}
  queue = deque([start])

  while queue:
    current = queue.popleft()
    for next in neighbors(buttons, current):
      if next not in seen:
        seen.add(next)
        queue.append(next)
  return seen


def main():
  numbers = set()
  with open("input.txt", "r") as file:
    line = [item[1:-1] for item in file.readline().strip().split(" ")]

  numbers = bfs(0, line)
  print(sum(numbers))


if __name__ == "__main__":
  main()
