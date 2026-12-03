
"""
Problem 009: Majority Element
Difficulty: Easy
Topic: Arrays and Hashing
Author: Rohit Roy

Approach 1: Hash Map
Approach 2: Boyer-Moore Voting Algorithm

Assumption: A majority element exists.
"""


def majority_element_hash(nums):
    """
    Time Complexity: O(n) average
    Space Complexity: O(n)
    """
    frequency = {}
    n = len(nums)

    for num in nums:
        frequency[num] = frequency.get(num, 0) + 1

        if frequency[num] > n // 2:
            return num

    return None


def majority_element_voting(nums):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num

        if num == candidate:
            count += 1
        else:
            count -= 1

    return candidate


if __name__ == "__main__":
    test_cases = [
        ([3, 2, 3], 3),
        ([2, 2, 1, 1, 1, 2, 2], 2),
        ([1], 1),
        ([5, 5, 5, 5], 5),
        ([-1, -1, 2], -1),
        ([4, 4, 2, 4, 3], 4)
    ]

    for nums, expected in test_cases:
        hash_result = majority_element_hash(nums)
        voting_result = majority_element_voting(nums)

        assert hash_result == expected
        assert voting_result == expected

        print(f"Array: {nums}")
        print(f"Hash Map Result: {hash_result}")
        print(f"Voting Result: {voting_result}")
        print("Test Passed\n")

    print("All test cases passed!")
