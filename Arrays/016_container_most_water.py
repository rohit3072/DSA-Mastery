
"""
Problem 016: Container With Most Water
Difficulty: Medium
Topic: Arrays, Two Pointers and Greedy
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Two Pointers
"""


def max_area_brute(height):
    """
    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    maximum = 0

    for i in range(len(height)):
        for j in range(i + 1, len(height)):

            width = j - i
            water = min(height[i], height[j])
            area = width * water

            maximum = max(maximum, area)

    return maximum


def max_area_optimized(height):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    left = 0
    right = len(height) - 1
    maximum = 0

    while left < right:

        width = right - left
        water = min(height[left], height[right])
        area = width * water

        maximum = max(maximum, area)

        # Move the shorter line
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return maximum


if __name__ == "__main__":

    test_cases = [
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),

        ([1, 1], 1),

        ([4, 3, 2, 1, 4], 16),

        ([1, 2, 1], 2),

        ([5, 5, 5, 5], 15),

        ([0, 0, 0], 0),

        ([1, 2, 3, 4, 5], 6),

        ([5, 4, 3, 2, 1], 6),

        ([], 0)
    ]

    for height, expected in test_cases:

        brute = max_area_brute(height)
        optimized = max_area_optimized(height)

        assert brute == expected
        assert optimized == expected

        print(f"Heights: {height}")
        print(f"Brute Force: {brute}")
        print(f"Optimized: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
