import codecs

def main():
  code_lens = []
  strings_data = []
  with open("input.txt") as f:
    for line in f:
      line = line.strip()
      code_lens.append(len(line))
      line = line[1:-1]
      result = codecs.decode(line, "unicode_escape")
      strings_data.append(len(result))

  print(code_lens)
  print(strings_data)
  print(sum(code_lens), sum(strings_data), sum(code_lens) - sum(strings_data))

if __name__ == "__main__":
  main()