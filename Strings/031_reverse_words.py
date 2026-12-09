
"""
Problem 031: Reverse Words in a String
Difficulty: Medium
Topic: Strings, Two Pointers
LeetCode: 151
"""


# Brute Force Approach
# Time: O(n) | Space: O(n)
def reverse_words_brute(s):
    words = s.split()
    return " ".join(words[::-1])


# Backward Traversal Approach
# Time: O(n) | Space: O(n)
def reverse_words(s):
    result = []
    i = len(s) - 1

    while i >= 0:

        # Skip unnecessary spaces
        while i >= 0 and s[i] == " ":
            i -= 1

        if i < 0:
            break

        # Mark the end of the word
        end = i

        # Find the beginning of the word
        while i >= 0 and s[i] != " ":
            i -= 1

        # Extract the word
        result.append(s[i + 1:end + 1])

    return " ".join(result)


# Alternative Python Approach
# Time: O(n) | Space: O(n)
def reverse_words_builtin(s):
    return " ".join(reversed(s.split()))


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("the sky is blue", "blue is sky the"),
        ("  hello world  ", "world hello"),
        ("a good   example", "example good a"),
        ("hello", "hello"),
        ("", ""),
        ("   ", ""),
        ("a b c", "c b a"),
        ("  Python  is  fun  ", "fun is Python"),
        ("one two three", "three two one"),
        ("  a  ", "a")
    ]

    for s, expected in test_cases:
        assert reverse_words_brute(s) == expected
        assert reverse_words(s) == expected
        assert reverse_words_builtin(s) == expected

    print("All test cases passed!")
