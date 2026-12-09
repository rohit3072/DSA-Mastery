
"""
Problem 033: Group Anagrams
Difficulty: Medium
Topic: Strings, Hashing, Sorting
LeetCode: 49
"""

from collections import defaultdict


# Basic Approach - Sorting and Hash Map
# Time: O(n * (1 + k log k)) | Space: O(n * (k + 1))
def group_anagrams_sorting(strs):
    groups = {}

    for word in strs:
        key = "".join(sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())


# Optimized Approach - Character Frequency
# Assumption: lowercase English letters only
# Time: O(n * (k + 26)) | Space: O(n * 26)
def group_anagrams(strs):
    groups = defaultdict(list)

    for word in strs:
        count = [0] * 26

        for char in word:
            count[ord(char) - ord("a")] += 1

        key = tuple(count)

        groups[key].append(word)

    return list(groups.values())


# Alternative Approach - defaultdict and Sorting
# Time: O(n * (1 + k log k)) | Space: O(n * (k + 1))
def group_anagrams_defaultdict(strs):
    groups = defaultdict(list)

    for word in strs:
        key = tuple(sorted(word))
        groups[key].append(word)

    return list(groups.values())


# Normalize results for order-independent testing
def normalize(groups):
    return sorted(sorted(group) for group in groups)


# Test Cases
if __name__ == "__main__":
    test_cases = [
        (
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
        ),
        ([""], [[""]]),
        (["a"], [["a"]]),
        ([], []),
        (["abc", "bca", "cab"], [["abc", "bca", "cab"]]),
        (["a", "b", "c"], [["a"], ["b"], ["c"]]),
        (["ab", "ba", "abc"], [["ab", "ba"], ["abc"]]),
        (["aa", "aa", "aa"], [["aa", "aa", "aa"]]),
        (["", ""], [["", ""]]),
        (["listen", "silent", "enlist"],
         [["listen", "silent", "enlist"]])
    ]

    for strs, expected in test_cases:
        assert normalize(group_anagrams_sorting(strs)) == normalize(expected)

        assert normalize(group_anagrams(strs)) == normalize(expected)

        assert normalize(group_anagrams_defaultdict(strs)) == normalize(expected)

    print("All test cases passed!")
