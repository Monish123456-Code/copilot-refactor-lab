# The bubble_sort function has been refactored.
def bubble_sort(numbers):
    """Return a list sorted in ascending order using bubble sort."""
    numbers = list(numbers)

    for i in range(len(numbers) - 1):
        swapped = False

        for j in range(len(numbers) - 1 - i):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        if not swapped:
            break

    return numbers


# The sum_of_squares function has been simplified.
def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers."""
    return sum(number**2 for number in numbers)
