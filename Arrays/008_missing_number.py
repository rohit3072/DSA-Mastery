
"""
Problem 008: Missing Number
Difficulty: Easy
Topic: Arrays, Mathematics and Bit Manipulation
Author: Rohit Roy

Approach 1: Mathematical Formula
Approach 2: XOR
"""


def missing_number_math(nums):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    n = len(nums)

    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)

    return expected_sum - actual_sum


def missing_number_xor(nums):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    result = len(nums)

    for i in range(len(nums)):
        result ^= i
        result ^= nums[i]

    return result


if __name__ == "__main__":
    test_cases = [
        ([3, 0, 1], 2),
        ([0, 1], 2),
        ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
        ([1], 0),
        ([0], 1),
        ([1, 2, 3], 0),
        ([], 0)
    ]

    for nums, expected in test_cases:
        math_result = missing_number_math(nums)
        xor_result = missing_number_xor(nums)

        assert math_result == expected
        assert xor_result == expected

        print(f"Array: {nums}")
        print(f"Mathematical Result: {math_result}")
        print(f"XOR Result: {xor_result}")
        print("Test Passed\n")

    print("All test cases passed!")
