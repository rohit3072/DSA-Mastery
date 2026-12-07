
"""
Problem 022: Maximum Product Subarray
Difficulty: Medium
Topic: Arrays, Dynamic Programming
Author: Rohit Roy
"""


# Approach 1: Brute Force
# Time: O(n^2)
# Space: O(1)

def max_product_brute(nums):
    result = nums[0]

    for i in range(len(nums)):
        product = 1

        for j in range(i, len(nums)):
            product *= nums[j]
            result = max(result, product)

    return result


# Approach 2: Optimized Dynamic Programming
# Time: O(n)
# Space: O(1)

def max_product(nums):
    current_max = nums[0]
    current_min = nums[0]
    result = nums[0]

    for i in range(1, len(nums)):
        num = nums[i]

        # Preserve previous maximum
        temp = current_max

        # Calculate new maximum product
        current_max = max(
            num,
            num * current_max,
            num * current_min
        )

        # Calculate new minimum product
        current_min = min(
            num,
            num * temp,
            num * current_min
        )

        # Update global maximum
        result = max(result, current_max)

    return result


# Test Cases

if __name__ == "__main__":

    test_cases = [
        ([2, 3, -2, 4], 6),
        ([-2, 0, -1], 0),
        ([-2, 3, -4], 24),
        ([-2], -2),
        ([0], 0),
        ([1, 2, 3, 4], 24),
        ([-1, -2, -3, -4], 24),
        ([0, 2, -5, -2, 0, 3], 20),
        ([-1, -2, -3], 6),
        ([3, -1, 4], 4)
    ]

    for i, (nums, expected) in enumerate(test_cases, 1):

        result1 = max_product_brute(nums)
        result2 = max_product(nums)

        assert result1 == expected
        assert result2 == expected

        print(f"Test Case {i}: PASSED")
        print(f"Input: {nums}")
        print(f"Output: {result2}")
        print("-" * 30)

    print("All test cases passed successfully!")
