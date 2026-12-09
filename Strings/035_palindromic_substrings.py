
"""
Problem 035: Palindromic Substrings
Difficulty: Medium
Topic: Strings, Expand Around Center, Dynamic Programming
LeetCode: 647
"""


# Brute Force Approach
# Time: O(n^3) | Space: O(n)
def count_substrings_brute(s):
    count = 0

    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            substring = s[i:j]

            if substring == substring[::-1]:
                count += 1

    return count


# Optimized Approach - Expand Around Center
# Time: O(n^2) | Space: O(1)
def count_substrings(s):

    def expand(left, right):
        count = 0

        while (
            left >= 0
            and right < len(s)
            and s[left] == s[right]
        ):
            count += 1
            left -= 1
            right += 1

        return count

    total = 0

    for i in range(len(s)):

        # Count odd-length palindromes
        total += expand(i, i)

        # Count even-length palindromes
        total += expand(i, i + 1)

    return total


# Alternative Approach - Dynamic Programming
# Time: O(n^2) | Space: O(n^2)
def count_substrings_dp(s):
    n = len(s)
    dp = [[False] * n for _ in range(n)]
    count = 0

    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1

            if s[i] == s[j]:
                if length <= 2 or dp[i + 1][j - 1]:
                    dp[i][j] = True
                    count += 1

    return count


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("abc", 3),
        ("aaa", 6),
        ("abba", 6),
        ("", 0),
        ("a", 1),
        ("aa", 3),
        ("aba", 4),
        ("aaaa", 10),
        ("racecar", 10),
        ("banana", 10),
        ("abcba", 7),
        ("abcd", 4)
    ]

    for s, expected in test_cases:
        assert count_substrings_brute(s) == expected
        assert count_substrings(s) == expected
        assert count_substrings_dp(s) == expected

    print("All test cases passed!")
