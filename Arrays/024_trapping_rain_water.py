
"""
Problem 024: Trapping Rain Water
Difficulty: Hard
Topic: Arrays, Two Pointers
Author: Rohit Roy
"""


# Approach 1: Brute Force
# Time: O(n^2)
# Space: O(n) due to slicing

def trap_brute(height):
    water = 0

    for i in range(len(height)):
        left_max = max(height[:i + 1])
        right_max = max(height[i:])

        water += min(left_max, right_max) - height[i]

    return water


# Approach 2: Prefix and Suffix Arrays
# Time: O(n)
# Space: O(n)

def trap_prefix_suffix(height):
    n = len(height)

    if n == 0:
        return 0

    left_max = [0] * n
    right_max = [0] * n

    left_max[0] = height[0]
    right_max[n - 1] = height[n - 1]

    for i in range(1, n):
        left_max[i] = max(
            left_max[i - 1], height[i]
        )

    for i in range(n - 2, -1, -1):
        right_max[i] = max(
            right_max[i + 1], height[i]
        )

    water = 0

    for i in range(n):
        water += min(
            left_max[i], right_max[i]
        ) - height[i]

    return water


# Approach 3: Optimized Two Pointers
# Time: O(n)
# Space: O(1)

def trap(height):
    left = 0
    right = len(height) - 1

    left_max = 0
    right_max = 0
    water = 0

    while left <= right:

        if left_max <= right_max:

            left_max = max(
                left_max, height[left]
            )

            water += left_max - height[left]
            left += 1

        else:

            right_max = max(
                right_max, height[right]
            )

            water += right_max - height[right]
            right -= 1

    return water


# Test Cases

if __name__ == "__main__":

    test_cases = [
        ([0,1,0,2,1,0,1,3,2,1,2,1], 6),
        ([4,2,0,3,2,5], 9),
        ([2,0,2], 2),
        ([3,0,0,3], 6),
        ([1,2,3,4,5], 0),
        ([5,4,3,2,1], 0),
        ([3,3,3,3], 0),
        ([0,0,0], 0),
        ([5], 0),
        ([], 0),
        ([5,0,5], 5),
        ([3,1,2,1,3], 5)
    ]

    for i, (height, expected) in enumerate(
        test_cases, 1
    ):

        result1 = trap_brute(height)
        result2 = trap_prefix_suffix(height)
        result3 = trap(height)

        assert result1 == expected
        assert result2 == expected
        assert result3 == expected

        print(f"Test Case {i}: PASSED")
        print(f"Input: {height}")
        print(f"Trapped Water: {result3}")
        print("-" * 30)

    print("All test cases passed successfully!")
