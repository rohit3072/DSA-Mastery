
"""
Problem 025: Merge Intervals
Difficulty: Medium
Topic: Arrays, Sorting, Greedy
Author: Rohit Roy
"""


# Approach 1: Brute Force
# Worst-case Time: O(n^3)
# Space: O(n)

def merge_brute(intervals):
    result = [list(interval) for interval in intervals]

    changed = True

    while changed:
        changed = False

        for i in range(len(result)):
            for j in range(i + 1, len(result)):

                a, b = result[i]
                c, d = result[j]

                if max(a, c) <= min(b, d):

                    result[i] = [
                        min(a, c),
                        max(b, d)
                    ]

                    result.pop(j)
                    changed = True
                    break

            if changed:
                break

    return sorted(result)


# Approach 2: Optimized Sorting and Greedy
# Time: O(n log n)
# Space: O(n)

def merge_intervals(intervals):

    if not intervals:
        return []

    # Sort intervals by starting value
    intervals = sorted(
        intervals,
        key=lambda x: x[0]
    )

    merged = []

    for start, end in intervals:

        # No overlap
        if not merged or start > merged[-1][1]:

            merged.append([start, end])

        # Overlapping intervals
        else:

            merged[-1][1] = max(
                merged[-1][1],
                end
            )

    return merged


# Test Cases

if __name__ == "__main__":

    test_cases = [
        (
            [[1,3], [2,6], [8,10], [15,18]],
            [[1,6], [8,10], [15,18]]
        ),
        (
            [[1,4], [4,5]],
            [[1,5]]
        ),
        (
            [[1,4], [2,3]],
            [[1,4]]
        ),
        (
            [[1,2], [3,4], [5,6]],
            [[1,2], [3,4], [5,6]]
        ),
        (
            [[5,7], [1,3], [2,6]],
            [[1,7]]
        ),
        (
            [[1,10], [2,5], [3,7]],
            [[1,10]]
        ),
        (
            [[1,1], [1,1]],
            [[1,1]]
        ),
        (
            [[5,8]],
            [[5,8]]
        ),
        (
            [],
            []
        ),
        (
            [[1,3], [3,5], [5,7]],
            [[1,7]]
        ),
        (
            [[-5,-2], [-3,1], [4,6]],
            [[-5,1], [4,6]]
        )
    ]

    for i, (intervals, expected) in enumerate(
        test_cases, 1
    ):

        result1 = merge_brute(intervals)
        result2 = merge_intervals(intervals)

        assert result1 == expected
        assert result2 == expected

        print(f"Test Case {i}: PASSED")
        print(f"Input: {intervals}")
        print(f"Output: {result2}")
        print("-" * 30)

    print("All test cases passed successfully!")
