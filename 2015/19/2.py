import random


def part2(m, o):
  steps = 0
  molecule = o

  while molecule != "e":
    previous = molecule

    for replacement, results in m.items():
      for result in results:
        if replacement in molecule:
          molecule = molecule.replace(replacement, result, 1)
          steps += 1
          break

        if molecule != previous:
          break

    if molecule == previous:
      return None

  return steps


def main():
  m = {}
  o = "CRnSiRnCaPTiMgYCaPTiRnFArSiThFArCaSiThSiThPBCaCaSiRnSiRnTiTiMgArPBCaPMgYPTiRnFArFArCaSiRnBPMgArPRnCaPTiRnFArCaSiThCaCaFArPBCaCaPTiTiRnFArCaSiRnSiAlYSiThRnFArArCaSiRnBFArCaCaSiRnSiThCaCaCaFYCaPTiBCaSiThCaSiThPMgArSiRnCaPBFYCaCaFArCaCaCaCaSiThCaSiRnPRnFArPBSiThPRnFArSiRnMgArCaFYFArCaSiRnSiAlArTiTiTiTiTiTiTiRnPMgArPTiTiTiBSiRnSiAlArTiTiRnPMgArCaFYBPBPTiRnSiRnMgArSiThCaFArCaSiThFArPRnFArCaSiRnTiBSiThSiRnSiAlYCaFArPRnFArSiThCaFArCaCaSiThCaCaCaSiRnPRnCaFArFYPMgArCaPBCaPBSiRnFYPBCaFArCaSiAl"
  with open("input.txt", "r") as file:
    for line in file:
      line = line.strip().split(" ")
      if line[2] in m:
        m[line[2]].append(line[0])
      else:
        m[line[2]] = [line[0]]

  lesgo = part2(m, o)

  print(lesgo)


if __name__ == "__main__":
  main()
