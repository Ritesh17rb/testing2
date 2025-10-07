# test_streak.py

import pytest
from create import longest_positive_streak

# Fixture to hold a list of test cases (input, expected_output)
@pytest.mark.parametrize("input_list, expected_output", [
    # Empty Input
    ([], 0),

    # Data with multiple streaks (ensure the Longest wins)
    ([1, 2, -1, 3, 4, 5, 0, 6], 3),     # Longest is [3, 4, 5]
    ([1, 2, 3, -1, 4, 5], 3),           # Longest is [1, 2, 3]

    # Inputs containing zeros and negatives (resets)
    ([1, 2, 0, 3, 4, -5, 6], 2),        # Longest is [3, 4]
    ([-1, -2, -3], 0),
    ([0, 0, 0], 0),
    ([5, 6, 7, 8, 0], 4),               # Streak ends at the end of list
    ([1], 1),
    ([2, 3, -1, 5, 6, 7, 0, 4], 3)      # Example from the brief
])
def test_longest_positive_streak(input_list, expected_output):
    """Test various scenarios for the longest_positive_streak function."""
    assert longest_positive_streak(input_list) == expected_output

def test_purity_and_determinism():
    """Ensure the function does not rely on or change global state."""
    # Test for determinism (same input, same output)
    test_input = [1, 2, -1, 3]
    result1 = longest_positive_streak(test_input)
    result2 = longest_positive_streak(test_input)
    assert result1 == result2

    # Test for purity (input list is not modified)
    original_input = [10, 20, -5]
    unchanged_input = list(original_input) # A copy for comparison
    longest_positive_streak(original_input)
    assert original_input == unchanged_input