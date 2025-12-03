from utils import ensure_min_two

def sum_values(numbers):
    """
    Receives a list of numbers and returns their total sum.
    """

    total_sum = 0

    for n in numbers:
        total_sum += n
    return total_sum



def sub_values(numbers):
    """
    Receives a list of numbers and returns their total subtraction.
    """
    ensure_min_two(numbers)

    total_subt = numbers[0] # Start with the first number of the list 

    for n in numbers[1:]:
        total_subt -= n
    return total_subt


def mult_values(numbers):
    """
    Receives a list of numbers and returns their product.
    """
    ensure_min_two(numbers)

    total_product = numbers[0]

    for n in numbers[1:]:
        total_product *= n
    return total_product


def division_values(numbers):
    """
    Receives a list of numbers and returns the division.
    """
    ensure_min_two(numbers)

    total_div = numbers[0]

    for n in numbers[1:]:
        if n == 0:
            raise ZeroDivisionError("Não é possível dividir por zero.")
        total_div /= n
    return total_div

