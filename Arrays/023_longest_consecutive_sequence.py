
"""
Problem 023: Longest Consecutive Sequence
Difficulty: Medium
Topic: Arrays, Hash Set
Author: Rohit Roy
"""


# Approach 1: Sorting
# Time: O(n log n)
# Space: O(n)

def longest_consecutive_sorting(nums):
    if not nums:
        return 0

    nums = sorted(nums)

    longest = 1
    current = 1

    for i in range(1, len(nums)):

        if nums[i] == nums[i - 1]:
            continue

        elif nums[i] == nums[i - 1] + 1:
            current += 1

        else:
            current = 1

        longest = max(longest, current)

    return longest


# Approach 2: Optimized Hash Set
# Average Time: O(n)
# Space: O(n)

def longest_consecutive(nums):

    num_set = set(nums)
    longest = 0

    for num in num_set:

        # Check whether num starts a sequence
        if num - 1 not in num_set:

            current_num = num
            current_length = 1

            # Extend the consecutive sequence
            while current_num + 1 in num_set:
                current_num += 1
                current_length += 1

            # Update the longest sequence
            longest = max(longest, current_length)

    return longest


# Test Cases

if __name__ == "__main__":

    test_cases = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([], 0),
        ([1], 1),
        ([1, 2, 3, 4, 5], 5),
        ([5, 4, 3, 2, 1], 5),
        ([1, 1, 2, 2, 3], 3),
        ([-3, -2, -1, 0, 1], 5),
        ([10, 20, 30], 1),
        ([1, 2, 3, 10, 11, 12, 13], 4)
    ]

    for i, (nums, expected) in enumerate(test_cases, 1):

        result1 = longest_consecutive_sorting(nums)
        result2 = longest_consecutive(nums)

        assert result1 == expected
        assert result2 == expected

        print(f"Test Case {i}: PASSED")
        print(f"Input: {nums}")
        print(f"Output: {result2}")
        print("-" * 30)

    print("All test cases passed successfully!")
