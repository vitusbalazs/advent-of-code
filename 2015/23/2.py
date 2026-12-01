def main():
  instructions = []
  with open("input.txt") as file:
    lines = file.readlines()
  for i in range(len(lines)):
    lines[i] = lines[i].strip().replace(",", "").split(" ")
    if lines[i][0] == "jmp":
      lines[i][1] = int(lines[i][1])
    elif lines[i][0] in ["jie", "jio"]:
      lines[i][2] = int(lines[i][2])
  instructions = lines

  i = 0
  a = 1
  b = 0
  while i < len(instructions):
    print("INSTRUCTION", instructions[i])
    if instructions[i][0] == "hlf":
      if instructions[i][1] == "a":
        print("A halved...")
        a //= 2
      else:
        print("B halved...")
        b //= 2
      i += 1
    elif instructions[i][0] == "tpl":
      if instructions[i][1] == "a":
        print("A tripled...")
        a *= 3
      else:
        print("B tripled...")
        b *= 3
      i += 1
    elif instructions[i][0] == "inc":
      if instructions[i][1] == "a":
        print("A incremented...")
        a += 1
      else:
        print("B incremented...")
        b += 1
      i += 1
    elif instructions[i][0] == "jmp":
      print("Jumping...")
      i += instructions[i][1]
    elif instructions[i][0] == "jie":
      if instructions[i][1] == "a" and a % 2 == 0:
        print("A is EVEN, jumping...")
        i += instructions[i][2]
      elif instructions[i][1] == "b" and b % 2 == 0:
        print("B is EVEN, jumping...")
        i += instructions[i][2]
      else:
        print("Not even, incrementing...")
        i += 1
    elif instructions[i][0] == "jio":
      if instructions[i][1] == "a" and a == 1:
        print("A is ODD, jumping...")
        i += instructions[i][2]
      elif instructions[i][1] == "b" and b == 1:
        print("B is ODD, jumping...")
        i += instructions[i][2]
      else:
        print("Not odd, incrementing...")
        i += 1
    print(a, b)
    print()

  print(b)


if __name__ == "__main__":
  main()
