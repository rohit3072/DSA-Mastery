
"""
Problem 038: Find All Anagrams in a String
Difficulty: Medium
Topic: Strings, Sliding Window, Hashing
LeetCode: 438
"""

from collections import Counter


# Brute Force Approach - Sorting
# Time: O(n * m log m) for m >= 2
# Auxiliary Space: O(m)
def find_anagrams_brute(s, p):
    result = []
    m = len(p)

    if m == 0 or m > len(s):
        return result

    target = sorted(p)

    for i in range(len(s) - m + 1):
        if sorted(s[i:i + m]) == target:
            result.append(i)

    return result


# Optimized Approach - Fixed-size Sliding Window
# Time: O(n) | Auxiliary Space: O(1)
# Assumption: lowercase English letters
def find_anagrams(s, p):
    n = len(s)
    m = len(p)
    result = []

    if m == 0 or m > n:
        return result

    target = [0] * 26
    window = [0] * 26

    # Initialize frequency arrays
    for i in range(m):
        target[ord(p[i]) - ord("a")] += 1
        window[ord(s[i]) - ord("a")] += 1

    # Check the first window
    if target == window:
        result.append(0)

    # Slide the window
    for right in range(m, n):

        # Add incoming character
        window[ord(s[right]) - ord("a")] += 1

        # Remove outgoing character
        window[ord(s[right - m]) - ord("a")] -= 1

        # Check whether an anagram exists
        if target == window:
            result.append(right - m + 1)

    return result


# Alternative Approach - Counter
# Time: O(n) | Auxiliary Space: O(1)
# Assumption: lowercase English letters
def find_anagrams_counter(s, p):
    n = len(s)
    m = len(p)
    result = []

    if m == 0 or m > n:
        return result

    target = Counter(p)
    window = Counter(s[:m])

    if target == window:
        result.append(0)

    for right in range(m, n):
        incoming = s[right]
        outgoing = s[right - m]

        window[incoming] += 1
        window[outgoing] -= 1

        if window[outgoing] == 0:
            del window[outgoing]

        if target == window:
            result.append(right - m + 1)

    return result


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("cbaebabacd", "abc", [0, 6]),
        ("abab", "ab", [0, 1, 2]),
        ("abcdef", "xyz", []),
        ("a", "a", [0]),
        ("a", "b", []),
        ("aaaa", "aa", [0, 1, 2]),
        ("abc", "abcd", []),
        ("abc", "abc", [0]),
        ("baa", "aa", [1]),
        ("abacbabc", "abc", [1, 2, 3, 5]),
        ("abcabc", "abc", [0, 1, 2, 3]),
        ("abababab", "aabb", [0, 1, 2, 3, 4]),
        ("", "abc", []),
        ("abc", "", []),
        ("", "", [])
    ]

    for s, p, expected in test_cases:
        assert find_anagrams_brute(s, p) == expected
        assert find_anagrams(s, p) == expected
        assert find_anagrams_counter(s, p) == expected

    print("All test cases passed!")
