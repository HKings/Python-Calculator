from utils import read_numbers
from operations import (sum_values, sub_values, mult_values, division_values)

print("\n=== Calculadora ===\n")


while True:
    print("\nEscolha a operação")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")

    choice = input("\nIntroduza a sua opção: ")

    if choice == "5":
        print("Obrigado, volte sempre!")
        break

    if choice not in ("1", "2", "3", "4"):
        print("Opção inválida. Escolha a opção entre 1 à 5, por favor!")
        continue
        

    numbers = read_numbers()

    try:
        if choice == "1":
            result = sum_values(numbers)
            print(f"O resultado da soma é: {result}")

        elif choice == "2":
            result = sub_values(numbers)
            print(f"O resultado da subtração é: {result}")

        elif choice == "3":
            result = mult_values(numbers)
            print(f"O resultado da multiplicação é: {result}")

        elif choice == "4":
            result = division_values(numbers)
            print(f"O resultado da divisão é: {result}")

    except Exception as e:
        print(f"Erro: {e}")