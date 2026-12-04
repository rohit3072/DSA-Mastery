
"""
Problem 014: Intersection of Two Arrays
Difficulty: Easy
Topic: Arrays and Hash Sets
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Hash Set
Approach 3: Python Set Intersection
"""


def intersection_brute(nums1, nums2):
    """
    Time Complexity: O(m * n)
    """
    result = set()

    for i in nums1:
        for j in nums2:
            if i == j:
                result.add(i)
                break

    return list(result)


def intersection_optimized(nums1, nums2):
    """
    Average Time Complexity: O(m + n)
    Auxiliary Space: O(min(m, n))
    """

    # Build the set from the smaller array
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    seen = set(nums1)
    result = set()

    for num in nums2:
        if num in seen:
            result.add(num)

    return list(result)


def intersection_python(nums1, nums2):
    """
    Average Time Complexity: O(m + n)
    Auxiliary Space: O(m + n)
    """
    return list(set(nums1) & set(nums2))


if __name__ == "__main__":

    test_cases = [
        ([1, 2, 2, 1], [2, 2], [2]),

        ([4, 9, 5], [9, 4, 9, 8, 4],
         [4, 9]),

        ([1, 2, 3], [4, 5, 6], []),

        ([1, 2, 3], [1, 2, 3],
         [1, 2, 3]),

        ([5, 5, 5], [5, 5], [5]),

        ([-3, -2, -1], [-2, 0, 1],
         [-2]),

        ([], [1, 2, 3], []),

        ([], [], [])
    ]

    for nums1, nums2, expected in test_cases:

        brute = intersection_brute(nums1, nums2)
        optimized = intersection_optimized(nums1, nums2)
        pythonic = intersection_python(nums1, nums2)

        assert sorted(brute) == sorted(expected)
        assert sorted(optimized) == sorted(expected)
        assert sorted(pythonic) == sorted(expected)

        print(f"Array 1: {nums1}")
        print(f"Array 2: {nums2}")
        print(f"Brute Force: {brute}")
        print(f"Optimized: {optimized}")
        print(f"Python Set: {pythonic}")
        print("Test Passed\n")

    print("All test cases passed!")
