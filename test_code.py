from main import bubble_sort, sum_of_squares


def test_bubble_sort_sorts_list():
    assert bubble_sort([5, 1, 4, 2, 8]) == [1, 2, 4, 5, 8]


def test_bubble_sort_handles_empty_list():
    assert bubble_sort([]) == []


def test_bubble_sort_does_not_mutate_input():
    numbers = [3, 1, 2]

    result = bubble_sort(numbers)

    assert result == [1, 2, 3]
    assert numbers == [3, 1, 2]


def test_sum_of_squares():
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_empty_list():
    assert sum_of_squares([]) == 0
