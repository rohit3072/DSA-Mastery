
"""
Problem 011: Rotate Array
Difficulty: Medium
Topic: Arrays and Two Pointers
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Three-Reversal Algorithm
"""


def rotate_brute(nums, k):
    """
    Time Complexity: O(n * k), after modulo
    Space Complexity: O(1)
    """
    if not nums:
        return nums

    k = k % len(nums)

    for _ in range(k):
        last = nums[-1]

        for i in range(len(nums) - 1, 0, -1):
            nums[i] = nums[i - 1]

        nums[0] = last

    return nums


def reverse(nums, left, right):
    """Reverse a section of the array."""
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]

        left += 1
        right -= 1


def rotate_optimized(nums, k):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    n = len(nums)

    if n == 0:
        return nums

    k = k % n

    if k == 0:
        return nums

    # Step 1: Reverse the entire array
    reverse(nums, 0, n - 1)

    # Step 2: Reverse the first k elements
    reverse(nums, 0, k - 1)

    # Step 3: Reverse the remaining elements
    reverse(nums, k, n - 1)

    return nums


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4, 5, 6, 7], 3,
         [5, 6, 7, 1, 2, 3, 4]),

        ([-1, -100, 3, 99], 2,
         [3, 99, -1, -100]),

        ([1, 2, 3], 0, [1, 2, 3]),

        ([1, 2, 3], 4, [3, 1, 2]),

        ([1, 2, 3], 3, [1, 2, 3]),

        ([7], 5, [7]),

        ([], 2, [])
    ]

    for nums, k, expected in test_cases:
        brute = rotate_brute(nums.copy(), k)
        optimized = rotate_optimized(nums.copy(), k)

        assert brute == expected
        assert optimized == expected

        print(f"Original Array: {nums}")
        print(f"Rotations: {k}")
        print(f"Brute Force: {brute}")
        print(f"Optimized: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
