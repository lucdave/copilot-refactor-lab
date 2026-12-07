import pytest
 
from main import bubble_sort, sum_of_squares


def test_bubble_sort_sorts_values():
    assert bubble_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]


def test_bubble_sort_handles_empty_and_already_sorted_lists():
    assert bubble_sort([]) == []
    assert bubble_sort([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_bubble_sort_accepts_iterables_and_does_not_modify_original():
    original = (3, 1, 2)

    assert bubble_sort(original) == [1, 2, 3]
    assert original == (3, 1, 2)


def test_bubble_sort_accepts_a_generator():
    values = (value for value in [5, 3, 4])

    assert bubble_sort(values) == [3, 4, 5]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([4, -2, 1], 21),
        ((number for number in [2, 3]), 13),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
