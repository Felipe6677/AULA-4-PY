print("---calculadora---")
n1 = float(input("digite um numero"))
n2 = float(input("digite um numero"))

resultado = n1 + n2
print("a soma é:", resultado)

resultado = n1 - n2
print("a sub é:", resultado)

resultado = n1 * n2
print("a mult é:", resultado)

if (n2 == 0):
    print("Não e possivel dividir por zero")
else:
    resultado = n1 / n2
    print("A divisão é:", resultado)