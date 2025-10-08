def calculadora():
    print("--- Calculadora ---")
    
    try:
        n1 = float(input("Digite um número: "))
        n2 = float(input("Digite outro número: "))
        operador = input("Informe o operador (+, -, /, *): ")
        
        if operador == '+':
            resultado = n1 + n2
        elif operador == '-':
            resultado = n1 - n2
        elif operador == '/':
            if n2 != 0:
                resultado = n1 / n2
            else:
                resultado = "Erro: Divisão por zero!"
        elif operador == '*':
            resultado = n1 * n2
        else:
            resultado = "Operador inválida!"
        
        print(f"Resultado: {resultado}")
    
    except ValueError:
        print("Erro: Entrada inválida! Digite apenas números.")

