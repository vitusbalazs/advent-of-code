def main():
  total = 0

  with open("input.txt", "r") as file:
    for line in file:
      l, w, h = map(int, line.strip().split("x"))

      total += (2*l*w + 2*w*h + 2*h*l + min(min(l*w, w*h), h*l))

      print(l, w, h)
      print(2*l*w, 2*w*h, 2*h*l, min(min(l*w, w*h), h*l))
      print("adding", (2*l*w + 2*w*h + 2*h*l + min(min(l*w, w*h), h*l)))
      print()

  print(total)


if __name__ == "__main__":
  main()
