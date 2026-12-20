from math import factorial


def permutation_by_number(n: int, number: int) -> list[int]:
    """Return the permutation of 1 through n at the given one-based rank.

    Raise ValueError if n is less than 1 or the rank is outside 1 through n!.
    """
    if n < 1:
        raise ValueError("n must be at least 1")

    block_size = factorial(n)
    if not 1 <= number <= block_size:
        raise ValueError("number must be between 1 and n!")

    available = list(range(1, n + 1))
    permutation = []
    index = number - 1
    for remaining in range(n, 0, -1):
        block_size //= remaining  # (remaining - 1)!
        choice, index = divmod(index, block_size)
        permutation.append(available.pop(choice))

    return permutation


def number_by_permutation(permutation: list[int]) -> int:
    """Return the one-based lexicographic rank of a permutation of 1 through n.

    Raise ValueError if the list is empty or does not contain each integer
    from 1 through its length exactly once.
    """
    if not isinstance(permutation, list) or not permutation:
        raise ValueError("permutation must be a non-empty list")

    n = len(permutation)
    available = list(range(1, n + 1))
    number = 1
    block_size = factorial(n)
    for position, element in enumerate(permutation):
        if (
            not isinstance(element, int)
            or isinstance(element, bool)
            or not 1 <= element <= n
        ):
            raise ValueError("permutation elements must be integers between 1 and n")

        choice = available.index(element)
        block_size //= n - position
        number += choice * block_size
        available.pop(choice)

    return number
