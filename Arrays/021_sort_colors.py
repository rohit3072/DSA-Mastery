
"""
Problem 021: Sort Colors
Difficulty: Medium
Topic: Arrays, Two Pointers
Algorithm: Dutch National Flag
Author: Rohit Roy
"""


# Approach 1: Counting Method
# Time: O(n)
# Space: O(1)

def sort_colors_counting(nums):
    zeros = nums.count(0)
    ones = nums.count(1)
    twos = nums.count(2)

    index = 0

    for value, count in [(0, zeros), (1, ones), (2, twos)]:
        for _ in range(count):
            nums[index] = value
            index += 1

    return nums


# Approach 2: Dutch National Flag Algorithm
# Time: O(n)
# Space: O(1)

def sort_colors(nums):
    low = 0
    mid = 0
    high = len(nums) - 1

    while mid <= high:

        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1

        elif nums[mid] == 1:
            mid += 1

        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1

    return nums


# Test Cases

if __name__ == "__main__":

    test_cases = [
        ([2, 0, 2, 1, 1, 0], [0, 0, 1, 1, 2, 2]),
        ([2, 0, 1], [0, 1, 2]),
        ([0, 0, 0], [0, 0, 0]),
        ([1, 1, 1], [1, 1, 1]),
        ([2, 2, 2], [2, 2, 2]),
        ([2, 2, 1, 1, 0, 0], [0, 0, 1, 1, 2, 2]),
        ([0, 1, 2], [0, 1, 2]),
        ([1], [1]),
        ([], [])
    ]

    for i, (nums, expected) in enumerate(test_cases, 1):

        result1 = sort_colors_counting(nums.copy())
        result2 = sort_colors(nums.copy())

        assert result1 == expected
        assert result2 == expected

        print(f"Test Case {i}: PASSED")
        print(f"Input: {nums}")
        print(f"Output: {result2}")
        print("-" * 30)

    print("All test cases passed successfully!")
