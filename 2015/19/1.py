def main():
  m = {}
  o = "CRnSiRnCaPTiMgYCaPTiRnFArSiThFArCaSiThSiThPBCaCaSiRnSiRnTiTiMgArPBCaPMgYPTiRnFArFArCaSiRnBPMgArPRnCaPTiRnFArCaSiThCaCaFArPBCaCaPTiTiRnFArCaSiRnSiAlYSiThRnFArArCaSiRnBFArCaCaSiRnSiThCaCaCaFYCaPTiBCaSiThCaSiThPMgArSiRnCaPBFYCaCaFArCaCaCaCaSiThCaSiRnPRnFArPBSiThPRnFArSiRnMgArCaFYFArCaSiRnSiAlArTiTiTiTiTiTiTiRnPMgArPTiTiTiBSiRnSiAlArTiTiRnPMgArCaFYBPBPTiRnSiRnMgArSiThCaFArCaSiThFArPRnFArCaSiRnTiBSiThSiRnSiAlYCaFArPRnFArSiThCaFArCaCaSiThCaCaCaSiRnPRnCaFArFYPMgArCaPBCaPBSiRnFYPBCaFArCaSiAl"
  n = set()
  with open("input.txt", "r") as file:
    for line in file:
      line = line.strip().split(" ")
      if line[0] in m:
        m[line[0]].append(line[2])
      else:
        m[line[0]] = [line[2]]

  print(m)

  i = 0
  while i < len(o):
    if o[i] in m:
      print(o[i], "van az m-ben")
      for j in m[o[i]]:
        new_string = o[:i] + j + o[i+1:]
        n.add(new_string)
    elif f"{o[i]}{o[i+1]}" in m:
      print(f"{o[i]}{o[i+1]} van az m-ben")
      if i == len(o)-1:
        i += 1
        continue
      for j in m[f"{o[i]}{o[i+1]}"]:
        new_string = o[:i] + j + o[i+2:]
        n.add(new_string)
      i += 1
    else:
      print(o[i], "nincs az m-ben")
    i += 1

  print(len(n))


if __name__ == "__main__":
  main()
