
"""
Problem 013: Merge Sorted Array
Difficulty: Easy
Topic: Arrays and Two Pointers
Author: Rohit Roy

Approach 1: Merge and Sort
Approach 2: Three Pointers
"""


def merge_brute(nums1, m, nums2, n):
    """
    Time Complexity: O((m+n) log(m+n))
    Space Complexity: O(m+n) worst case
    """
    for i in range(n):
        nums1[m + i] = nums2[i]

    nums1.sort()

    return nums1


def merge_optimized(nums1, m, nums2, n):
    """
    Time Complexity: O(m+n)
    Space Complexity: O(1)
    """
    i = m - 1
    j = n - 1
    k = m + n - 1

    while j >= 0:

        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1

        else:
            nums1[k] = nums2[j]
            j -= 1

        k -= 1

    return nums1


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 0, 0, 0], 3,
         [2, 5, 6], 3,
         [1, 2, 2, 3, 5, 6]),

        ([1], 1, [], 0, [1]),

        ([0], 0, [1], 1, [1]),

        ([4, 5, 6, 0, 0, 0], 3,
         [1, 2, 3], 3,
         [1, 2, 3, 4, 5, 6]),

        ([-3, -1, 0, 0], 2,
         [-2, 2], 2,
         [-3, -2, -1, 2]),

        ([1, 1, 0, 0], 2,
         [1, 1], 2,
         [1, 1, 1, 1]),

        ([], 0, [], 0, [])
    ]

    for nums1, m, nums2, n, expected in test_cases:

        brute = merge_brute(
            nums1.copy(), m, nums2, n
        )

        optimized = merge_optimized(
            nums1.copy(), m, nums2, n
        )

        assert brute == expected
        assert optimized == expected

        print(f"Array 1: {nums1[:m]}")
        print(f"Array 2: {nums2}")
        print(f"Brute Force: {brute}")
        print(f"Optimized: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
