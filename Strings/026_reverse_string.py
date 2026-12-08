
"""
Problem 026: Reverse String
Difficulty: Easy
Topic: Strings, Two Pointers
LeetCode: 344
"""


# Brute Force Approach
# Time: O(n) | Space: O(n)
def reverse_string_brute(s):
    s[:] = s[::-1]
    return s


# Optimized Approach - Two Pointers
# Time: O(n) | Space: O(1)
def reverse_string(s):
    left = 0
    right = len(s) - 1

    while left < right:
        s[left], s[right] = s[right], s[left]

        left += 1
        right -= 1

    return s


# Test Cases
if __name__ == "__main__":
    test_cases = [
        (list("hello"), list("olleh")),
        (list("Hannah"), list("hannaH")),
        (list("a"), list("a")),
        ([], []),
        (list("abcd"), list("dcba")),
        (list("madam"), list("madam"))
    ]

    for s, expected in test_cases:
        assert reverse_string_brute(s.copy()) == expected
        assert reverse_string(s.copy()) == expected

    print("All test cases passed!")
