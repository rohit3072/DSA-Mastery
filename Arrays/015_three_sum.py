
"""
Problem 015: 3Sum
Difficulty: Medium
Topic: Arrays, Sorting and Two Pointers
Author: Rohit Roy

Approach 1: Brute Force
Approach 2: Sorting and Two Pointers
"""


def three_sum_brute(nums):
    """
    Time Complexity: O(n^3)
    """
    result = set()
    n = len(nums)

    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):

                if nums[i] + nums[j] + nums[k] == 0:

                    triplet = tuple(sorted(
                        [nums[i], nums[j], nums[k]]
                    ))

                    result.add(triplet)

    return [list(t) for t in result]


def three_sum_optimized(nums):
    """
    Time Complexity: O(n^2)
    Auxiliary Space: O(n) worst case,
    excluding output, due to Python sorting.
    """
    nums.sort()
    result = []
    n = len(nums)

    for i in range(n - 2):

        # No zero sum is possible after this
        if nums[i] > 0:
            break

        # Skip duplicate fixed elements
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left = i + 1
        right = n - 1

        while left < right:

            total = nums[i] + nums[left] + nums[right]

            if total == 0:

                result.append([
                    nums[i], nums[left], nums[right]
                ])

                left += 1
                right -= 1

                # Skip duplicate left elements
                while left < right and \
                        nums[left] == nums[left - 1]:
                    left += 1

                # Skip duplicate right elements
                while left < right and \
                        nums[right] == nums[right + 1]:
                    right -= 1

            elif total < 0:
                left += 1

            else:
                right -= 1

    return result


if __name__ == "__main__":

    test_cases = [
        ([-1, 0, 1, 2, -1, -4],
         [[-1, -1, 2], [-1, 0, 1]]),

        ([0, 1, 1], []),

        ([0, 0, 0], [[0, 0, 0]]),

        ([0, 0, 0, 0], [[0, 0, 0]]),

        ([-2, 0, 0, 2, 2], [[-2, 0, 2]]),

        ([1, 2, 3, 4], []),

        ([-3, -2, -1], []),

        ([], []),

        ([1, -1], [])
    ]

    for nums, expected in test_cases:

        brute = three_sum_brute(nums.copy())
        optimized = three_sum_optimized(nums.copy())

        assert sorted(brute) == sorted(expected)
        assert sorted(optimized) == sorted(expected)

        print(f"Array: {nums}")
        print(f"Brute Force: {brute}")
        print(f"Optimized: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
