
"""
Problem 006: Contains Duplicate
Difficulty: Easy
Topic: Arrays and Hashing
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Hash Set
"""


def contains_duplicate_brute(nums):
    """
    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True

    return False


def contains_duplicate_set(nums):
    """
    Time Complexity: O(n) average
    Space Complexity: O(n)
    """
    seen = set()

    for num in nums:
        if num in seen:
            return True

        seen.add(num)

    return False


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([5, 5, 5], True),
        ([7], False),
        ([], False),
        ([-1, -2, -1], True),
        ([0, 1, 2, 0], True)
    ]

    for nums, expected in test_cases:
        brute = contains_duplicate_brute(nums)
        optimized = contains_duplicate_set(nums)

        assert brute == expected
        assert optimized == expected

        print(f"Array: {nums}")
        print(f"Brute Force: {brute}")
        print(f"Hash Set: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
