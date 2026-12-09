
"""
Problem 034: Longest Palindromic Substring
Difficulty: Medium
Topic: Strings, Two Pointers, Expand Around Center
LeetCode: 5
"""


# Brute Force Approach
# Time: O(n^3) | Space: O(n)
def longest_palindrome_brute(s):
    longest = ""

    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            substring = s[i:j]

            if substring == substring[::-1]:
                if len(substring) > len(longest):
                    longest = substring

    return longest


# Optimized Approach - Expand Around Center
# Time: O(n^2) | Auxiliary Space: O(1)
def longest_palindrome(s):
    if not s:
        return ""

    start = 0
    max_length = 1

    def expand(left, right):
        while (
            left >= 0
            and right < len(s)
            and s[left] == s[right]
        ):
            left -= 1
            right += 1

        return left + 1, right - left - 1

    for i in range(len(s)):

        # Odd-length palindrome
        odd_start, odd_length = expand(i, i)

        # Even-length palindrome
        even_start, even_length = expand(i, i + 1)

        if odd_length > max_length:
            start = odd_start
            max_length = odd_length

        if even_length > max_length:
            start = even_start
            max_length = even_length

    return s[start:start + max_length]


# Alternative Approach - Dynamic Programming
# Time: O(n^2) | Space: O(n^2)
def longest_palindrome_dp(s):
    n = len(s)

    if n == 0:
        return ""

    dp = [[False] * n for _ in range(n)]

    start = 0
    max_length = 1

    for i in range(n):
        dp[i][i] = True

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1

            if s[i] == s[j]:
                if length == 2 or dp[i + 1][j - 1]:
                    dp[i][j] = True

                    if length > max_length:
                        start = i
                        max_length = length

    return s[start:start + max_length]


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("babad", {"bab", "aba"}),
        ("cbbd", {"bb"}),
        ("racecar", {"racecar"}),
        ("a", {"a"}),
        ("", {""}),
        ("aaaa", {"aaaa"}),
        ("abc", {"a", "b", "c"}),
        ("abba", {"abba"}),
        ("banana", {"anana"}),
        ("forgeeksskeegfor", {"geeksskeeg"}),
        ("noon", {"noon"}),
        ("abacdfgdcaba", {"aba"})
    ]

    for s, expected in test_cases:
        assert longest_palindrome_brute(s) in expected
        assert longest_palindrome(s) in expected
        assert longest_palindrome_dp(s) in expected

    print("All test cases passed!")
