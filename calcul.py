prompt = input("Entre un calcul : ")
calcul = prompt.split(' ')


if calcul[1] == "+":
  print(float(calcul[0])+float(calcul[2]))
elif calcul[1] == "-":
  print(float(calcul[0])-float(calcul[2]))
elif calcul[1] == "/":
  print(float(calcul[0])/float(calcul[2]))
elif calcul[1] == "*":
  print(float(calcul[0])*float(calcul[2]))
