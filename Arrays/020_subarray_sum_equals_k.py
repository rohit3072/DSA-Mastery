
"""
Problem 020: Subarray Sum Equals K
Difficulty: Medium
Topic: Arrays, Prefix Sum and Hash Maps
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Prefix Sum and Hash Map
"""


def subarray_sum_brute(nums, k):
    """
    Time Complexity: O(n^2)
    Auxiliary Space: O(1)
    """
    count = 0

    for i in range(len(nums)):

        total = 0

        for j in range(i, len(nums)):

            total += nums[j]

            if total == k:
                count += 1

    return count


def subarray_sum_optimized(nums, k):
    """
    Average Time Complexity: O(n)
    Auxiliary Space: O(n)
    """

    prefix_frequency = {0: 1}

    prefix_sum = 0
    count = 0

    for num in nums:

        # Update running prefix sum
        prefix_sum += num

        # Find the required previous prefix
        required = prefix_sum - k

        # Count all matching subarrays
        count += prefix_frequency.get(required, 0)

        # Store the current prefix frequency
        prefix_frequency[prefix_sum] = (
            prefix_frequency.get(prefix_sum, 0) + 1
        )

    return count


if __name__ == "__main__":

    test_cases = [
        ([1, 1, 1], 2, 2),

        ([1, 2, 3], 3, 2),

        ([1, 2, 3, -2, 2], 3, 4),

        ([0, 0, 0], 0, 6),

        ([1, -1, 0], 0, 3),

        ([3], 3, 1),

        ([1, 2, 3], 10, 0),

        ([-1, -1, 1], 0, 1),

        ([1, -1, 1, -1], 0, 4),

        ([], 0, 0)
    ]

    for nums, k, expected in test_cases:

        brute = subarray_sum_brute(nums, k)
        optimized = subarray_sum_optimized(nums, k)

        assert brute == expected
        assert optimized == expected

        print(f"Array: {nums}")
        print(f"Target: {k}")
        print(f"Brute Force: {brute}")
        print(f"Optimized: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
