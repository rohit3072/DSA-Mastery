
"""
Problem 019: Find All Duplicates in an Array
Difficulty: Medium
Topic: Arrays, Hash Sets and Index Marking
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Hash Set
Approach 3: In-place Index Marking
"""


def find_duplicates_brute(nums):
    """
    Time Complexity: O(n^2)
    Auxiliary Space: O(n)
    """
    result = set()

    for num in nums:
        if nums.count(num) == 2:
            result.add(num)

    return list(result)


def find_duplicates_hashset(nums):
    """
    Average Time Complexity: O(n)
    Auxiliary Space: O(n)
    """
    seen = set()
    result = []

    for num in nums:

        if num in seen:
            result.append(num)
        else:
            seen.add(num)

    return result


def find_duplicates_optimized(nums):
    """
    Time Complexity: O(n)
    Auxiliary Space: O(1), excluding output
    """
    result = []

    for num in nums:

        index = abs(num) - 1

        # Already visited: duplicate found
        if nums[index] < 0:
            result.append(abs(num))

        # First occurrence: mark as visited
        else:
            nums[index] = -nums[index]

    # Restore the original array
    for i in range(len(nums)):
        nums[i] = abs(nums[i])

    return result


if __name__ == "__main__":

    test_cases = [
        ([4, 3, 2, 7, 8, 2, 3, 1], [2, 3]),

        ([1, 1, 2], [1]),

        ([1], []),

        ([1, 2, 3, 4], []),

        ([1, 1, 2, 2], [1, 2]),

        ([2, 2], [2]),

        ([3, 1, 3, 2], [3]),

        ([4, 4, 2, 2], [2, 4]),

        ([], [])
    ]

    for nums, expected in test_cases:

        original = nums.copy()

        brute = find_duplicates_brute(nums)
        hashset = find_duplicates_hashset(nums)
        optimized = find_duplicates_optimized(nums)

        assert sorted(brute) == sorted(expected)
        assert sorted(hashset) == sorted(expected)
        assert sorted(optimized) == sorted(expected)

        # Verify original array is restored
        assert nums == original

        print(f"Array: {nums}")
        print(f"Brute Force: {brute}")
        print(f"Hash Set: {hashset}")
        print(f"Optimized: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
