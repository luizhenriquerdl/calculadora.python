def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Erro: divisão por zero!"
    return a / b

def calculadora():
    while True:
        print("\n=== Calculadora com Menu ===")
        print("1 - Soma")
        print("2 - Subtração")
        print("3 - Multiplicação")
        print("4 - Divisão")
        print("0 - Sair")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Entrada inválida! Digite apenas números.")
            continue

        if opcao == 0:
            print("Encerrando a calculadora... Até mais!")
            break

        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Entrada inválida! Digite apenas números.")
            continue

        if opcao == 1:
            resultado = soma(num1, num2)
        elif opcao == 2:
            resultado = subtracao(num1, num2)
        elif opcao == 3:
            resultado = multiplicacao(num1, num2)
        elif opcao == 4:
            resultado = divisao(num1, num2)
        else:
            resultado = "Opção inválida!"

        print(f"Resultado: {resultado}")

# Executa a calculadora
calculadora()
