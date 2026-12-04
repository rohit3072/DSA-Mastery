
"""
Problem 012: Product of Array Except Self
Difficulty: Medium
Topic: Arrays, Prefix and Suffix Products
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Prefix and Suffix Products
"""


def product_brute(nums):
    """
    Time Complexity: O(n^2)
    Auxiliary Space: O(1), excluding output
    """
    result = []

    for i in range(len(nums)):
        product = 1

        for j in range(len(nums)):
            if i != j:
                product *= nums[j]

        result.append(product)

    return result


def product_optimized(nums):
    """
    Time Complexity: O(n)
    Auxiliary Space: O(1), excluding output
    """
    n = len(nums)
    result = [1] * n

    # Pass 1: Calculate prefix products
    prefix = 1

    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    # Pass 2: Calculate suffix products
    suffix = 1

    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4], [24, 12, 8, 6]),

        ([-1, 1, 0, -3, 3],
         [0, 0, 9, 0, 0]),

        ([0, 0, 2, 3], [0, 0, 0, 0]),

        ([2, 3], [3, 2]),

        ([1, 1, 1], [1, 1, 1]),

        ([-2, -3, -4], [12, 8, 6]),

        ([5], [1]),

        ([], [])
    ]

    for nums, expected in test_cases:
        brute = product_brute(nums)
        optimized = product_optimized(nums)

        assert brute == expected
        assert optimized == expected

        print(f"Array: {nums}")
        print(f"Brute Force: {brute}")
        print(f"Optimized: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
