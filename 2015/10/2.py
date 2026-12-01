def play(inputt):
  char = inputt[0]
  i = 0
  length = 0
  new = ""
  while i < len(inputt):
    if inputt[i] == char:
      length += 1
      i += 1
    else:
      new += str(length) + inputt[i-1]
      length = 1
      char = inputt[i]
      i += 1

  new += str(length) + inputt[i-1]
  return new

def main():
  inputt = "1113222113"
  for _ in range(50):
    inputt = play(inputt)
  print(len(inputt))

if __name__ == "__main__":
  main()