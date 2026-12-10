
"""
Problem 037: Permutation in String
Difficulty: Medium
Topic: Strings, Sliding Window, Hashing
LeetCode: 567
"""

from collections import Counter


# Brute Force Approach - Sorting
# Time: O(n * m log m) for m >= 2
# Space: O(m)
def check_inclusion_brute(s1, s2):
    m = len(s1)
    n = len(s2)

    if m > n:
        return False

    target = sorted(s1)

    for i in range(n - m + 1):
        window = s2[i:i + m]

        if sorted(window) == target:
            return True

    return False


# Optimized Approach - Fixed-size Sliding Window
# Time: O(n) | Space: O(1)
# Assumption: lowercase English letters
def check_inclusion(s1, s2):
    m = len(s1)
    n = len(s2)

    if m > n:
        return False

    target = [0] * 26
    window = [0] * 26

    # Initialize frequency arrays
    for i in range(m):
        target[ord(s1[i]) - ord("a")] += 1
        window[ord(s2[i]) - ord("a")] += 1

    if target == window:
        return True

    # Slide the window
    for right in range(m, n):

        # Add incoming character
        window[ord(s2[right]) - ord("a")] += 1

        # Remove outgoing character
        window[ord(s2[right - m]) - ord("a")] -= 1

        if target == window:
            return True

    return False


# Alternative Approach - Counter
# Time: O(n) | Space: O(1)
# Assumption: lowercase English letters
def check_inclusion_counter(s1, s2):
    m = len(s1)
    n = len(s2)

    if m > n:
        return False

    target = Counter(s1)
    window = Counter(s2[:m])

    if target == window:
        return True

    for right in range(m, n):
        incoming = s2[right]
        outgoing = s2[right - m]

        window[incoming] += 1
        window[outgoing] -= 1

        if window[outgoing] == 0:
            del window[outgoing]

        if target == window:
            return True

    return False


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("ab", "eidbaooo", True),
        ("ab", "eidboaoo", False),
        ("abc", "dcba", True),
        ("a", "a", True),
        ("a", "b", False),
        ("abc", "ab", False),
        ("abc", "abc", True),
        ("abc", "def", False),
        ("aab", "eidabaooo", True),
        ("aab", "abb", False),
        ("adc", "dcda", True),
        ("", "abc", True),
        ("abc", "", False),
        ("", "", True),
        ("abcd", "zzdcbazz", True)
    ]

    for s1, s2, expected in test_cases:
        assert check_inclusion_brute(s1, s2) == expected
        assert check_inclusion(s1, s2) == expected
        assert check_inclusion_counter(s1, s2) == expected

    print("All test cases passed!")
