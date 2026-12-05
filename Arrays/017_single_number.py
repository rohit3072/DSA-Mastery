
"""
Problem 017: Single Number
Difficulty: Easy
Topic: Arrays and Bit Manipulation
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Hash Map
Approach 3: XOR Bit Manipulation
"""


def single_number_brute(nums):
    """
    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    for num in nums:
        if nums.count(num) == 1:
            return num


def single_number_hashmap(nums):
    """
    Average Time Complexity: O(n)
    Space Complexity: O(n)
    """
    frequency = {}

    for num in nums:
        frequency[num] = frequency.get(num, 0) + 1

    for num, count in frequency.items():
        if count == 1:
            return num


def single_number_optimized(nums):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    result = 0

    for num in nums:
        result ^= num

    return result


if __name__ == "__main__":

    test_cases = [
        ([2, 2, 1], 1),

        ([4, 1, 2, 1, 2], 4),

        ([1], 1),

        ([0, 1, 1], 0),

        ([-1, -1, -2], -2),

        ([7, 3, 7, 5, 3], 5),

        ([100, 200, 100, 300, 200], 300),

        ([0, 0, -5], -5)
    ]

    for nums, expected in test_cases:

        brute = single_number_brute(nums)
        hashmap = single_number_hashmap(nums)
        optimized = single_number_optimized(nums)

        assert brute == expected
        assert hashmap == expected
        assert optimized == expected

        print(f"Array: {nums}")
        print(f"Brute Force: {brute}")
        print(f"Hash Map: {hashmap}")
        print(f"Optimized XOR: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
