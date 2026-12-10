
"""
Problem 036: Longest Repeating Character Replacement
Difficulty: Medium
Topic: Strings, Sliding Window, Hashing
LeetCode: 424
"""


# Brute Force Approach
# Time: O(n^2) | Space: O(1)
def character_replacement_brute(s, k):
    max_length = 0

    for i in range(len(s)):
        frequency = {}
        max_freq = 0

        for j in range(i, len(s)):
            char = s[j]

            frequency[char] = frequency.get(char, 0) + 1
            max_freq = max(max_freq, frequency[char])

            if j - i + 1 - max_freq <= k:
                max_length = max(max_length, j - i + 1)
            else:
                break

    return max_length


# Optimized Approach - Sliding Window
# Time: O(n) | Space: O(1)
def character_replacement(s, k):
    frequency = {}
    left = 0
    max_freq = 0
    max_length = 0

    for right, char in enumerate(s):

        frequency[char] = frequency.get(char, 0) + 1

        max_freq = max(max_freq, frequency[char])

        while right - left + 1 - max_freq > k:
            frequency[s[left]] -= 1
            left += 1

        max_length = max(
            max_length, right - left + 1
        )

    return max_length


# Alternative Approach - Frequency Array
# Time: O(n) | Space: O(1)
def character_replacement_array(s, k):
    frequency = [0] * 26
    left = 0
    max_freq = 0
    max_length = 0

    for right, char in enumerate(s):
        index = ord(char) - ord("A")

        frequency[index] += 1

        max_freq = max(max_freq, frequency[index])

        while right - left + 1 - max_freq > k:
            frequency[ord(s[left]) - ord("A")] -= 1
            left += 1

        max_length = max(
            max_length, right - left + 1
        )

    return max_length


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("ABAB", 2, 4),
        ("AABABBA", 1, 4),
        ("AAAA", 0, 4),
        ("ABCD", 0, 1),
        ("ABCD", 2, 3),
        ("A", 0, 1),
        ("", 0, 0),
        ("BAAA", 0, 3),
        ("ABCDE", 5, 5),
        ("AAAB", 1, 4),
        ("ABBB", 2, 4),
        ("ABCABC", 1, 2)
    ]

    for s, k, expected in test_cases:
        assert character_replacement_brute(s, k) == expected
        assert character_replacement(s, k) == expected
        assert character_replacement_array(s, k) == expected

    print("All test cases passed!")
