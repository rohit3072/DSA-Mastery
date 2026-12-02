
"""
Problem 003: Reverse an Array
Difficulty: Easy
Topic: Arrays and Two Pointers
Author: Rohit Roy

Reverse an array in place without using
built-in reverse() or slicing.
"""


def reverse_array(nums):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    left = 0
    right = len(nums) - 1

    while left < right:
        nums[left], nums[right] = nums[right], nums[left]

        left += 1
        right -= 1

    return nums


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
        ([10, 20, 30, 40], [40, 30, 20, 10]),
        ([7], [7]),
        ([], []),
        ([5, 5, 5], [5, 5, 5]),
        ([-1, -2, -3], [-3, -2, -1])
    ]

    for nums, expected in test_cases:
        print(f"Original Array: {nums}")

        result = reverse_array(nums)

        assert result == expected

        print(f"Reversed Array: {result}")
        print("Test Passed\n")

    print("All test cases passed!")
