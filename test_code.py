import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([2, 2, 1], [1, 2, 2]),
        ([], []),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_accepts_iterables():
    assert bubble_sort((3, 1, 2)) == [1, 2, 3]


def test_bubble_sort_does_not_modify_original_list():
    numbers = [3, 1, 2]

    bubble_sort(numbers)

    assert numbers == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0], 0),
        ([], 0),
        ([2, -2], 8),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
