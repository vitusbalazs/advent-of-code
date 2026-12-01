def main():
  total = 0

  with open("input.txt", "r") as file:
    for line in file:
      l, w, h = map(int, line.strip().split("x"))

      if l <= w and l <= h:
        small1 = l
        if w < h:
          small2 = w
        else:
          small2 = h
      elif w <= l and w <= h:
        small1 = w
        if l < h:
          small2 = l
        else:
          small2 = h
      elif h <= l and h <= w:
        small1 = h
        if l < w:
          small2 = l
        else:
          small2 = w

      ribbon1 = (small1 * 2) + (small2 * 2)
      ribbon2 = l * w * h

      total += (ribbon1 + ribbon2)

      print(l, w, h)
      print("small1", small1, "small2", small2)
      print("ribbon1", ribbon1, "ribbon2", ribbon2)
      print()

  print(total)


if __name__ == "__main__":
  main()
