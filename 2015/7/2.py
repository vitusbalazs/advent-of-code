def convert_number(value):
  try:
    number = int(value)
    return True, number
  except ValueError:
    return False, 0


def get_signal(value, signals):
  try:
    return int(value)
  except ValueError:
    return signals.get(value)


def main():
  instructions = {}
  signals = {}

  with open("input.txt", "r") as file:
    for line in file:
      line_stripped = line.strip().split(" ")

      key = line_stripped[-1]
      instructions[key] = line_stripped

      can_convert, number = convert_number(line_stripped[0])
      if can_convert and line_stripped[1] == "->":
        signals[key] = number
        del instructions[key]

  print(signals)

  while len(instructions) > 0:
    progress = False
    for i in list(instructions):
      row = instructions[i]
      # print(row)
      if row[1] == "->":
        if row[0] in signals:
          # print("ASSIGN", row[0], "to", row[2])
          signals[row[2]] = signals[row[0]]
          del instructions[i]
          progress = True
      elif row[0] == "NOT":
        if row[1] in signals:
          # print("NOT", row[1], "into", row[3])
          signals[row[3]] = ~signals[row[1]] & 0xFFFF
          del instructions[i]
          progress = True
      elif row[1] == "OR":
        if row[0] in signals and row[2] in signals:
          # print("OR", row[0], "and", row[2])
          signals[row[4]] = signals[row[0]] | signals[row[2]]
          del instructions[i]
          progress = True
      elif row[1] == "AND":
        left = get_signal(row[0], signals)
        right = get_signal(row[2], signals)
        if left is not None and right is not None:
          # print("AND", left, "and", right)
          signals[row[4]] = left & right
          del instructions[i]
          progress = True
      elif row[1] == "RSHIFT":
        if row[0] in signals:
          # print("RSHIFT", row[0], "by", int(row[2]))
          signals[row[4]] = signals[row[0]] >> int(row[2])
          del instructions[i]
          progress = True
      elif row[1] == "LSHIFT":
        if row[0] in signals:
          # print("LSHIFT", row[0], "by", int(row[2]))
          signals[row[4]] = (signals[row[0]] << int(row[2])) & 0xFFFF
          del instructions[i]
          progress = True

    if not progress:
      print("Stuck! Remaining instructions:", instructions)
      break

  signals["b"] = signals["a"]

  instructions = {}
  for i in list(signals):
    if i != "b":
      del signals[i]

  print(signals)

  with open("input.txt", "r") as file:
    for line in file:
      line_stripped = line.strip().split(" ")

      if (line_stripped[-1] == "b"):
        print(line_stripped, "CONTINUE")
        continue

      key = line_stripped[-1]
      instructions[key] = line_stripped

      can_convert, number = convert_number(line_stripped[0])
      if can_convert and line_stripped[1] == "->":
        signals[key] = number
        del instructions[key]

  while len(instructions) > 0:
    progress = False
    for i in list(instructions):
      row = instructions[i]
      # print(row)
      if row[1] == "->":
        if row[0] in signals:
          # print("ASSIGN", row[0], "to", row[2])
          signals[row[2]] = signals[row[0]]
          del instructions[i]
          progress = True
      elif row[0] == "NOT":
        if row[1] in signals:
          # print("NOT", row[1], "into", row[3])
          signals[row[3]] = ~signals[row[1]] & 0xFFFF
          del instructions[i]
          progress = True
      elif row[1] == "OR":
        if row[0] in signals and row[2] in signals:
          # print("OR", row[0], "and", row[2])
          signals[row[4]] = signals[row[0]] | signals[row[2]]
          del instructions[i]
          progress = True
      elif row[1] == "AND":
        left = get_signal(row[0], signals)
        right = get_signal(row[2], signals)
        if left is not None and right is not None:
          # print("AND", left, "and", right)
          signals[row[4]] = left & right
          del instructions[i]
          progress = True
      elif row[1] == "RSHIFT":
        if row[0] in signals:
          # print("RSHIFT", row[0], "by", int(row[2]))
          signals[row[4]] = signals[row[0]] >> int(row[2])
          del instructions[i]
          progress = True
      elif row[1] == "LSHIFT":
        if row[0] in signals:
          # print("LSHIFT", row[0], "by", int(row[2]))
          signals[row[4]] = (signals[row[0]] << int(row[2])) & 0xFFFF
          del instructions[i]
          progress = True

    if not progress:
      print("Stuck! Remaining instructions:", instructions)
      break

  print(signals)


if __name__ == "__main__":
  main()
