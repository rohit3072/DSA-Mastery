
"""
Problem 007: Best Time to Buy and Sell Stock
Difficulty: Easy
Topic: Arrays and Greedy Algorithm
Author: Rohit Roy
"""


def max_profit_brute(prices):
    """
    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    max_profit = 0

    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            profit = prices[j] - prices[i]
            max_profit = max(max_profit, profit)

    return max_profit


def max_profit_greedy(prices):
    """
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not prices:
        return 0

    min_price = prices[0]
    max_profit = 0

    for i in range(1, len(prices)):
        price = prices[i]
        profit = price - min_price

        max_profit = max(max_profit, profit)
        min_price = min(min_price, price)

    return max_profit


if __name__ == "__main__":
    test_cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([1, 2, 3, 4, 5], 4),
        ([5], 0),
        ([3, 3, 3], 0),
        ([], 0)
    ]

    for prices, expected in test_cases:
        brute = max_profit_brute(prices)
        optimized = max_profit_greedy(prices)

        assert brute == expected
        assert optimized == expected

        print(f"Prices: {prices}")
        print(f"Maximum Profit: {optimized}")
        print("Test Passed\n")

    print("All test cases passed!")
