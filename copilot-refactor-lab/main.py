"""Small collection of utility functions for sorting and numeric calculations."""


def bubble_sort(values):
    """Return a copy of an iterable sorted in ascending order.

    Args:
        values: An iterable containing mutually comparable values.

    Returns:
        A new list containing the values in ascending order.

    The original iterable is not modified.
    """
    # Refactored bubble_sort implementation.
    values = list(values)
    end = len(values)

    while end > 1:
        end_of_swaps = 0

        for i in range(1, end):
            if values[i - 1] > values[i]:
                values[i - 1], values[i] = values[i], values[i - 1]
                end_of_swaps = i

        if end_of_swaps == 0:
            break

        end = end_of_swaps

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers in an iterable.

    Args:
        numbers: An iterable of numeric values that support multiplication
            and addition.

    Returns:
        The sum of each numeric value multiplied by itself.
    """
    # Simplified implementation.
    return sum(x * x for x in numbers)