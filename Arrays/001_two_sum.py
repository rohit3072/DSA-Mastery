
"""
Problem 001: Two Sum
Difficulty: Easy
Topic: Arrays and Hash Maps
Author: Rohit Roy

Return the indices of two numbers that add up
to the given target.
"""


def two_sum_brute(nums, target):
    """
    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

    return []


def two_sum(nums, target):
    """
    Time Complexity: O(n) average
    Space Complexity: O(n)
    """
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []


if __name__ == "__main__":
    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([-1, -2, -3, -4], -7, [2, 3]),
        ([1, 2, 3], 10, [])
    ]

    for nums, target, expected in test_cases:
        result = two_sum(nums, target)

        assert result == expected
        assert two_sum_brute(nums, target) == expected

        print(f"Input: {nums}, Target: {target}")
        print(f"Output: {result}")
        print("Test Passed\n")

    print("All test cases passed!")
