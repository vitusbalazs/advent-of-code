import hashlib


def main():
  input = "bgvyzdsv"
  number = 1

  while number < 10000000:
    check = input + str(number)
    md5 = hashlib.md5(check.encode()).hexdigest()

    # print(check, md5)

    if md5.startswith("000000"):
      print(md5, check)
      print("FOUND!")
      break

    number += 1


if __name__ == "__main__":
  main()
