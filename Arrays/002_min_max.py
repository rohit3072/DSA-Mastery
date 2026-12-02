
"""
Problem 002: Find Maximum and Minimum
Difficulty: Easy
Topic: Arrays
Author: Rohit Roy

Find the minimum and maximum elements
without using built-in min() and max().
"""


def find_min_max(nums):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not nums:
        raise ValueError("Array cannot be empty")

    minimum = nums[0]
    maximum = nums[0]

    for i in range(1, len(nums)):
        if nums[i] < minimum:
            minimum = nums[i]

        if nums[i] > maximum:
            maximum = nums[i]

    return minimum, maximum


if __name__ == "__main__":
    test_cases = [
        ([12, 5, 8, 21, 3, 17], (3, 21)),
        ([1, 2, 3, 4, 5], (1, 5)),
        ([-10, -5, -20, -2], (-20, -2)),
        ([7], (7, 7)),
        ([5, 5, 5, 5], (5, 5)),
        ([0, -1, 10, -20], (-20, 10))
    ]

    for nums, expected in test_cases:
        result = find_min_max(nums)

        assert result == expected

        print(f"Array: {nums}")
        print(f"Minimum: {result[0]}")
        print(f"Maximum: {result[1]}")
        print("Test Passed\n")

    print("All test cases passed!")
