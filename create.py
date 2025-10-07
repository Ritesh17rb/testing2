# create.py

from typing import List

def longest_positive_streak(nums: List[int]) -> int:
    """
    Returns the length of the longest run of consecutive values strictly greater than 0.
    Non-positive numbers (0 or negatives) reset the count.
    An empty list returns 0.
    The function is deterministic and pure.
    """
    max_streak = 0
    current_streak = 0

    for num in nums:
        if num > 0:
            # If the number is positive, increase the current streak
            current_streak += 1
        else:
            # If the number is non-positive (<= 0), the streak is broken
            # We record the max_streak before resetting
            max_streak = max(max_streak, current_streak)
            current_streak = 0

    # After the loop, the current_streak might be the longest streak
    # (if the list ended with a positive streak)
    max_streak = max(max_streak, current_streak)

    return max_streak

# Example runs for testing locally (optional)
if __name__ == '__main__':
    print(f"Test 1: {longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4])}")  # Expected: 3
    print(f"Test 2: {longest_positive_streak([])}")                       # Expected: 0
    print(f"Test 3: {longest_positive_streak([1, 1, 1])}")                 # Expected: 3