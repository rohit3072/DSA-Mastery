
"""
Problem 030: First Unique Character in a String
Difficulty: Easy
Topic: Strings, Hashing
LeetCode: 387
"""

from collections import Counter


# Brute Force Approach
# Time: O(n^2) | Space: O(1)
def first_unique_brute(s):
    for i in range(len(s)):
        if s.count(s[i]) == 1:
            return i

    return -1


# Optimized Approach - Hash Map
# Time: O(n) | Space: O(k)
def first_unique_character(s):
    frequency = {}

    for char in s:
        frequency[char] = frequency.get(char, 0) + 1

    for i, char in enumerate(s):
        if frequency[char] == 1:
            return i

    return -1


# Alternative Approach - Counter
# Time: O(n) | Space: O(k)
def first_unique_counter(s):
    frequency = Counter(s)

    for i, char in enumerate(s):
        if frequency[char] == 1:
            return i

    return -1


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("leetcode", 0),
        ("loveleetcode", 2),
        ("aabb", -1),
        ("a", 0),
        ("", -1),
        ("abcabc", -1),
        ("aabbc", 4),
        ("aabbcddee", 4),
        ("abcdef", 0),
        ("zzyxxy", -1)
    ]

    for s, expected in test_cases:
        assert first_unique_brute(s) == expected
        assert first_unique_character(s) == expected
        assert first_unique_counter(s) == expected

    print("All test cases passed!")
