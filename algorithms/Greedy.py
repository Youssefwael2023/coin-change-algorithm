import time

def coin_change_greedy(amount, coins):
    coins.sort(reverse=True)
    num_coins = 0
    coins_used = []
    remaining = amount

    for coin in coins:
        while remaining >= coin:
            remaining -= coin
            num_coins += 1
            coins_used.append(coin)

    if remaining == 0:
        return num_coins, coins_used
    else:
        return -1, []

def empirical_analysis_greedy():
    test_cases = [
        (10, [10], "Best Case: Single coin matches amount"),
        (150, [1, 5, 10], "Average Case: Multiple coins needed"),
        (1200, [1, 3, 4], "Worst Case: Small denominations with complex solution"),
    ]

    print("Empirical Analysis of Coin Change Greedy Algorithm\n")
    for amount, coins, description in test_cases:
        start_time = time.time()
        min_coins, coins_used = coin_change_greedy(amount, coins)
        end_time = time.time()

        print(f"{description}")
        print(f"Amount: {amount}, Coins: {coins}")
        print(f"Minimum Coins Needed: {min_coins}")
        print(f"Coins Used: {coins_used}")
        print(f"Execution Time: {end_time - start_time:.6f} seconds")
        print("-" * 50)

def main():
    empirical_analysis_greedy()

if __name__ == "__main__":
    main()
