
"""
Problem 028: Valid Anagram
Difficulty: Easy
Topic: Strings, Hashing
LeetCode: 242
"""


# Brute Force Approach - Sorting
# Time: O(n log n) | Space: O(n)
def is_anagram_brute(s, t):
    if len(s) != len(t):
        return False

    return sorted(s) == sorted(t)


# Optimized Approach - Hash Map
# Time: O(n) | Space: O(k)
def is_anagram(s, t):
    if len(s) != len(t):
        return False

    frequency = {}

    for char in s:
        frequency[char] = frequency.get(char, 0) + 1

    for char in t:
        if frequency.get(char, 0) == 0:
            return False

        frequency[char] -= 1

    return True


# Python Built-in Approach - Counter
# Time: O(n) | Space: O(k)
from collections import Counter


def is_anagram_counter(s, t):
    return Counter(s) == Counter(t)


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("listen", "silent", True),
        ("hello", "world", False),
        ("a", "a", True),
        ("a", "b", False),
        ("", "", True),
        ("ab", "abc", False),
        ("aabb", "abab", True),
        ("aacc", "ccac", False)
    ]

    for s, t, expected in test_cases:
        assert is_anagram_brute(s, t) == expected
        assert is_anagram(s, t) == expected
        assert is_anagram_counter(s, t) == expected

    print("All test cases passed!")
