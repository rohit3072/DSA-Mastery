
"""
Problem 040: Valid Parentheses
Difficulty: Easy
Topic: Strings, Stack, Hashing
LeetCode: 20
"""


# Brute Force Approach - String Replacement
# Time: O(n^2) | Space: O(n)
def is_valid_brute(s):
    while "()" in s or "[]" in s or "{}" in s:
        s = s.replace("()", "")
        s = s.replace("[]", "")
        s = s.replace("{}", "")

    return s == ""


# Optimized Approach - Stack and Hash Map
# Time: O(n) | Space: O(n)
def is_valid(s):
    stack = []

    pairs = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    for char in s:

        # Opening bracket
        if char in "([{":
            stack.append(char)

        # Closing bracket
        else:
            if not stack or stack[-1] != pairs[char]:
                return False

            stack.pop()

    return not stack


# Alternative Approach - Expected Closing Brackets
# Time: O(n) | Space: O(n)
def is_valid_alternative(s):
    stack = []

    pairs = {
        "(": ")",
        "[": "]",
        "{": "}"
    }

    for char in s:

        if char in pairs:
            stack.append(pairs[char])

        elif not stack or stack.pop() != char:
            return False

    return not stack


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True),
        ("", True),
        ("(", False),
        (")", False),
        ("((()))", True),
        ("((()", False),
        ("())", False),
        ("{[()]}", True),
        ("{[(])}", False),
        ("[][][]", True),
        ("}{", False),
        ("({[]})", True),
        ("(([]){})", True),
        ("[(])", False)
    ]

    for s, expected in test_cases:
        assert is_valid_brute(s) == expected
        assert is_valid(s) == expected
        assert is_valid_alternative(s) == expected

    print("All test cases passed!")
