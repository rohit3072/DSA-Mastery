
"""
Problem 004: Move Zeroes
Difficulty: Easy
Topic: Arrays and Two Pointers
Author: Rohit Roy
"""


def move_zeroes(nums):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    left = 0

    for right in range(len(nums)):
        if nums[right] != 0:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1

    return nums


if __name__ == "__main__":
    test_cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0, 0, 0], [0, 0, 0]),
        ([1, 2, 3], [1, 2, 3]),
        ([0], [0]),
        ([], []),
        ([0, -1, 0, -2], [-1, -2, 0, 0])
    ]

    for nums, expected in test_cases:
        print(f"Original Array: {nums}")

        result = move_zeroes(nums)

        assert result == expected

        print(f"Modified Array: {result}")
        print("Test Passed\n")

    print("All test cases passed!")
