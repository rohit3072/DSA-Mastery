
"""
Problem 032: Longest Substring Without Repeating Characters
Difficulty: Medium
Topic: Strings, Sliding Window, Hashing
LeetCode: 3
"""


# Brute Force Approach
# Time: O(n^2) | Space: O(k)
def longest_substring_brute(s):
    max_length = 0

    for i in range(len(s)):
        seen = set()

        for j in range(i, len(s)):
            if s[j] in seen:
                break

            seen.add(s[j])
            max_length = max(max_length, j - i + 1)

    return max_length


# Optimized Approach - Sliding Window
# Time: O(n) | Space: O(k)
def longest_substring(s):
    seen = set()
    left = 0
    max_length = 0

    for right in range(len(s)):

        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        seen.add(s[right])

        max_length = max(
            max_length, right - left + 1
        )

    return max_length


# Alternative Approach - Hash Map
# Time: O(n) | Space: O(k)
def longest_substring_hashmap(s):
    last_seen = {}
    left = 0
    max_length = 0

    for right, char in enumerate(s):

        if char in last_seen:
            left = max(left, last_seen[char] + 1)

        last_seen[char] = right

        max_length = max(
            max_length, right - left + 1
        )

    return max_length


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("", 0),
        ("a", 1),
        ("abcdef", 6),
        ("abba", 2),
        ("dvdf", 3),
        ("aab", 2),
        ("tmmzuxt", 5),
        (" ", 1),
        ("123123", 3)
    ]

    for s, expected in test_cases:
        assert longest_substring_brute(s) == expected
        assert longest_substring(s) == expected
        assert longest_substring_hashmap(s) == expected

    print("All test cases passed!")
