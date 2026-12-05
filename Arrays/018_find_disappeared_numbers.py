
"""
Problem 018: Find All Numbers Disappeared in an Array
Difficulty: Easy
Topic: Arrays, Hash Sets and Index Marking
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Hash Set
Approach 3: In-place Index Marking
"""


def find_disappeared_brute(nums):
    """
    Time Complexity: O(n^2)
    Auxiliary Space: O(1), excluding output
    """
    result = []

    for num in range(1, len(nums) + 1):
        if num not in nums:
            result.append(num)

    return result


def find_disappeared_hashset(nums):
    """
    Average Time Complexity: O(n)
    Auxiliary Space: O(n)
    """
    seen = set(nums)
    result = []

    for num in range(1, len(nums) + 1):
        if num not in seen:
            result.append(num)

    return result


def find_disappeared_optimized(nums):
    """
    Time Complexity: O(n)
    Auxiliary Space: O(1), excluding output

    Note: Temporarily modifies the input array.
    """
    result = []

    # Mark all numbers that are present
    for num in nums:

        index = abs(num) - 1

        nums[index] = -abs(nums[index])

    # Find missing numbers
    for i in range(len(nums)):

        if nums[i] > 0:
            result.append(i + 1)

    # Restore the original array
    for i in range(len(nums)):
        nums[i] = abs(nums[i])

    return result


if __name__ == "__main__":

    test_cases = [
        ([4, 3, 2, 7, 8, 2, 3, 1], [5, 6]),

        ([1, 1], [2]),

        ([1, 2, 3, 4, 5], []),

        ([2, 2, 2, 2], [1, 3, 4]),

        ([1], []),

        ([1, 1, 1, 1], [2, 3, 4]),

        ([3, 3, 3], [1, 2]),

        ([2, 1, 4, 4], [3]),

        ([], [])
    ]

    for nums, expected in test_cases:

        original = nums.copy()

        brute = find_disappeared_brute(nums)
        hashset = find_disappeared_hashset(nums)
        optimized = find_disappeared_optimized(nums)

        assert brute == expected
        assert hashset == expected
        assert optimized == expected

        # Verify that input has been restored
        assert nums == original

        print(f"Array: {nums}")
        print(f"Brute Force: {brute}")
        print(f"Hash Set: {hashset}")
        print(f"Optimized: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
