
"""
Problem 029: Longest Common Prefix
Difficulty: Easy
Topic: Strings, String Traversal
LeetCode: 14
"""


# Brute Force Approach - Horizontal Scanning
# Time: O(n * m + m^2) | Space: O(m)
def longest_common_prefix_brute(strs):
    if not strs:
        return ""

    prefix = strs[0]

    for word in strs[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

            if not prefix:
                return ""

    return prefix


# Optimized Approach - Vertical Scanning
# Time: O(n * m) | Auxiliary Space: O(1)
def longest_common_prefix(strs):
    if not strs:
        return ""

    for i in range(len(strs[0])):
        char = strs[0][i]

        for word in strs:
            if i >= len(word) or word[i] != char:
                return strs[0][:i]

    return strs[0]


# Alternative Approach - Sorting
# Time: O(n * m * log n) | Space: O(n + m)
def longest_common_prefix_sorting(strs):
    if not strs:
        return ""

    words = sorted(strs)

    first = words[0]
    last = words[-1]

    i = 0

    while i < min(len(first), len(last)):
        if first[i] != last[i]:
            break

        i += 1

    return first[:i]


# Test Cases
if __name__ == "__main__":
    test_cases = [
        (["flower", "flow", "flight"], "fl"),
        (["dog", "racecar", "car"], ""),
        (["apple", "application", "app"], "app"),
        (["hello"], "hello"),
        (["", "abc"], ""),
        ([], ""),
        (["same", "same", "same"], "same"),
        (["abc", "ab", "a"], "a"),
        (["car", "card", "care"], "car"),
        (["a", "b", "c"], "")
    ]

    for strs, expected in test_cases:
        assert longest_common_prefix_brute(strs) == expected
        assert longest_common_prefix(strs) == expected
        assert longest_common_prefix_sorting(strs) == expected

    print("All test cases passed!")
