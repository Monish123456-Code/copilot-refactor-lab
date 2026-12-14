# This function has been refactored for efficiency.
def bubble_sort(items):
    """Return a new list sorted in ascending order using bubble sort."""
    sorted_items = items.copy()
    n = len(sorted_items)

    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if sorted_items[j] > sorted_items[j + 1]:
                sorted_items[j], sorted_items[j + 1] = sorted_items[j + 1], sorted_items[j]
                swapped = True

        if not swapped:
            break

    return sorted_items


# This function has been simplified.
def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers."""
    return sum(number ** 2 for number in numbers)
