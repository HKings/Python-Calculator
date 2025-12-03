def read_numbers():
    """
    Asks the user for multiple numbers until they type 0.
    Returns a list of floats.
    """

    numbers = []

    while True:
        user_input = input("Introduza o número (ou '0' para terminar): ")

        # Validate if the input is a number
        try:
            value = float(user_input)
        except ValueError:
            print("Por favor introduza apenas números.")
            continue

        if value == 0:
            break

        numbers.append(value)

    return numbers


def ensure_min_two(numbers):
    """
    Ensures there are at least 2 numbers.
    """

    if len(numbers) < 2:
        raise ValueError("É necessário 2 números para esta operação!")