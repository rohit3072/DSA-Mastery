
"""
Problem 005: Maximum Subarray
Difficulty: Medium
Topic: Arrays and Dynamic Programming
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Kadane's Algorithm
"""


def max_subarray_brute(nums):
    """
    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    if not nums:
        raise ValueError("Array cannot be empty")

    max_sum = nums[0]

    for i in range(len(nums)):
        current_sum = 0

        for j in range(i, len(nums)):
            current_sum += nums[j]
            max_sum = max(max_sum, current_sum)

    return max_sum


def max_subarray_kadane(nums):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not nums:
        raise ValueError("Array cannot be empty")

    current_sum = nums[0]
    max_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(
            nums[i], current_sum + nums[i]
        )

        max_sum = max(max_sum, current_sum)

    return max_sum


if __name__ == "__main__":
    test_cases = [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
        ([-3, -2, -5, -1], -1),
        ([0, 0, 0], 0),
        ([1, 2, 3, 4], 10),
        ([-2, 3, -1, 5, -6], 7)
    ]

    for nums, expected in test_cases:
        brute = max_subarray_brute(nums)
        kadane = max_subarray_kadane(nums)

        assert brute == expected
        assert kadane == expected

        print(f"Array: {nums}")
        print(f"Brute Force: {brute}")
        print(f"Kadane's Algorithm: {kadane}")
        print("Test Passed\n")

    print("All test cases passed!")
