import pytest

from permutations import number_by_permutation, permutation_by_number

LEXICOGRAPHIC_CASES = [
    ([1, 3, 2], 2),
    ([2, 3, 1], 4),
    ([3, 2, 5, 4, 1], 60),
    ([1, 2, 3, 4], 1),
    ([4, 3, 2, 1], 24),
    ([1], 1),
]


@pytest.mark.parametrize("permutation, number", LEXICOGRAPHIC_CASES)
def test_permutation_by_number(permutation: list[int], number: int) -> None:
    assert permutation_by_number(len(permutation), number) == permutation


@pytest.mark.parametrize("permutation, number", LEXICOGRAPHIC_CASES)
def test_number_by_permutation(permutation: list[int], number: int) -> None:
    assert number_by_permutation(permutation) == number


@pytest.mark.parametrize("n, number", [(0, 1), (-1, 1), (3, 0), (3, -1), (3, 7)])
def test_permutation_by_number_rejects_invalid_input(n: int, number: int) -> None:
    with pytest.raises(ValueError):
        permutation_by_number(n, number)


@pytest.mark.parametrize(
    "permutation", [[], [1, 1, 3], [0, 1, 2], [-1, 1, 2], [1, 2, 4]]
)
def test_number_by_permutation_rejects_invalid_input(permutation: list[int]) -> None:
    with pytest.raises(ValueError):
        number_by_permutation(permutation)
