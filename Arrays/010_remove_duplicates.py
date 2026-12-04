
"""
Problem 010: Remove Duplicates from Sorted Array
Difficulty: Easy
Topic: Arrays and Two Pointers
Author: Rohit Roy

Remove duplicates in place and return
the number of unique elements.
"""


def remove_duplicates(nums):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not nums:
        return 0

    left = 0

    for right in range(1, len(nums)):
        if nums[right] != nums[left]:
            left += 1
            nums[left] = nums[right]

    return left + 1


if __name__ == "__main__":
    test_cases = [
        ([1, 1, 2], [1, 2]),
        ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4],
         [0, 1, 2, 3, 4]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([5, 5, 5, 5], [5]),
        ([7], [7]),
        ([], []),
        ([-3, -3, -1, 0, 0], [-3, -1, 0])
    ]

    for nums, expected in test_cases:
        print(f"Original Array: {nums}")

        k = remove_duplicates(nums)

        assert k == len(expected)
        assert nums[:k] == expected

        print(f"Unique Count: {k}")
        print(f"Modified Array: {nums[:k]}")
        print("Test Passed\n")

    print("All test cases passed!")
