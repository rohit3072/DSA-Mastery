
"""
Problem 027: Valid Palindrome
Difficulty: Easy
Topic: Strings, Two Pointers
LeetCode: 125
"""


# Brute Force Approach
# Time: O(n) | Space: O(n)
def is_palindrome_brute(s):
    cleaned = "".join(c.lower() for c in s if c.isalnum())

    return cleaned == cleaned[::-1]


# Optimized Approach - Two Pointers
# Time: O(n) | Space: O(1)
def is_palindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:

        while left < right and not s[left].isalnum():
            left += 1

        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


# Test Cases
if __name__ == "__main__":
    test_cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("Racecar", True),
        ("hello", False),
        ("", True),
        ("0P", False),
        ("12321", True),
        ("!!!", True),
        ("a.", True)
    ]

    for s, expected in test_cases:
        assert is_palindrome_brute(s) == expected
        assert is_palindrome(s) == expected

    print("All test cases passed!")
