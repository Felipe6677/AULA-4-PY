print("---calculadora---")
n1 = float(input("digite um numero"))
n2 = float(input("digite um numero"))
operador = input("informe o operador (+.-,/,*)")

if operador =='+':
    resultado = (n1 + n2)

    elif operador =='-':
    resultado = (n1 - n2)

   elif operador =='/':
    resultado = (n1 / n2)

   else operador =='*':
    resultado = (n1 * n2)

    print(f"resultado: (resultado)")