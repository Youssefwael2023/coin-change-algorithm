import time

def coin_change_brute_force(coins, amount):
    if amount == 0:
        return 0
    if amount < 0:
        return -1

    min_coins = float('inf') 
    for coin in coins:
        result = coin_change_brute_force(coins, amount - coin)
        if result != -1:
            min_coins = min(min_coins, result + 1)

    return min_coins if min_coins != float('inf') else -1

def empirical_analysis_brute_force():
    test_cases = [
        (10, [10], "Best Case: Single coin matches amount"),
        (15, [1, 5, 10], "Average Case: Multiple coins needed"),
        (33, [1, 7, 8], "Worst Case: Small denominations with complex solution"),
    ]

    for amount, coins, description in test_cases:
        start_time = time.time()
        min_coins = coin_change_brute_force(coins, amount)
        end_time = time.time()

        print(f"{description}")
        print(f"Amount: {amount}, Coins: {coins}")
        print(f"Minimum Coins Needed: {min_coins}")
        print(f"Execution Time: {end_time - start_time:.6f} seconds")
        print("-" * 50)

def main():
    empirical_analysis_brute_force()

if __name__ == "__main__":
    main()
