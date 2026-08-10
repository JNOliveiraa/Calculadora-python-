def main ():
    print("=== Calculadora Básica ===")
    print("Operações disponíveis: ")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplacação")
    print("4 - Divisão")
    print("0 - Sair\n")

    while True: 
        try: 
            opcao = input("Escola uma (0 a 4): ")

            if opcao == "0":
                print("Calculadora encerrada. Até mais!")
                break

            if opcao not in ["1", "2", "3", "4"]:
                print("Opção inválida! Tente novamente. \n")
                continue

            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número"))

            if opcao == "1":
                resultado = num1 + num2
                print(f"\nResultado: {num1} + {num2} = {resultado}\n")

            elif opcao == "2": 
                resultado = num1 - num2
                print(f"\nResultado: {num1} - {num2} = {resultado}\n")

            elif opcao == "3":
                resultado = num1 * num2
                print(f"\nResultado: {num1} * {num2} = {resultado}\n")

            elif opcao == "4": 
                if num2 == 0:
                    print("\nErro: Não é possivel dividir")
                else:
                    resultado = num1 / num2
                    print(f"\nResultado: {num1} / {num2} = {resultado}\n")
                
        except ValueError:
            print("Erro: Digite apenas número válidos!\n")


if __name__ == "__main__":
    main()