
"""
Problem 039: Minimum Window Substring
Difficulty: Hard
Topic: Strings, Sliding Window, Hashing
LeetCode: 76
"""

from collections import Counter, defaultdict


# Brute Force Approach
# Time: O(n^2 * d)
def min_window_brute(s, t):
    if not t or len(t) > len(s):
        return ""

    target = Counter(t)
    result = ""

    for i in range(len(s)):
        window = Counter()

        for j in range(i, len(s)):
            window[s[j]] += 1

            if all(
                window[c] >= target[c]
                for c in target
            ):
                if not result or j - i + 1 < len(result):
                    result = s[i:j + 1]

                break

    return result


# Optimized Approach - Sliding Window
# Time: O(n + m) | Auxiliary Space: O(d)
def min_window(s, t):
    if not t or len(t) > len(s):
        return ""

    target = Counter(t)
    window = defaultdict(int)

    required = len(target)
    formed = 0

    left = 0
    min_length = float("inf")
    start = 0

    for right, char in enumerate(s):

        # Expand the window
        if char in target:
            window[char] += 1

            if window[char] == target[char]:
                formed += 1

        # Shrink while the window is valid
        while formed == required:

            length = right - left + 1

            if length < min_length:
                min_length = length
                start = left

            outgoing = s[left]

            if outgoing in target:
                window[outgoing] -= 1

                if window[outgoing] < target[outgoing]:
                    formed -= 1

            left += 1

    if min_length == float("inf"):
        return ""

    return s[start:start + min_length]


# Alternative Approach - Missing Character Count
# Time: O(n + m) | Auxiliary Space: O(d)
def min_window_missing(s, t):
    if not t or len(t) > len(s):
        return ""

    need = Counter(t)
    missing = len(t)

    left = 0
    start = 0
    min_length = float("inf")

    for right, char in enumerate(s):

        if char in need:
            if need[char] > 0:
                missing -= 1

            need[char] -= 1

        while missing == 0:

            length = right - left + 1

            if length < min_length:
                min_length = length
                start = left

            outgoing = s[left]

            if outgoing in need:
                need[outgoing] += 1

                if need[outgoing] > 0:
                    missing += 1

            left += 1

    if min_length == float("inf"):
        return ""

    return s[start:start + min_length]


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("ADOBECODEBANC", "ABC", "BANC"),
        ("a", "a", "a"),
        ("a", "aa", ""),
        ("ab", "b", "b"),
        ("aa", "aa", "aa"),
        ("abc", "d", ""),
        ("abc", "abc", "abc"),
        ("aaflslflsldkalskaaa", "aaa", "aaa"),
        ("bba", "ab", "ba"),
        ("abdecfab", "abc", "cfab"),
        ("ABAACBAB", "AABC", "BAAC"),
        ("ABC", "abc", ""),
        ("", "abc", ""),
        ("abc", "", ""),
        ("", "", "")
    ]

    for s, t, expected in test_cases:
        assert min_window_brute(s, t) == expected
        assert min_window(s, t) == expected
        assert min_window_missing(s, t) == expected

    print("All test cases passed!")
