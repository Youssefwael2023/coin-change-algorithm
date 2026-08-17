import time

def coin_change(amount, coins):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0  
    
    coin_used = [-1] * (amount + 1)
    
    for coin in coins:
        for i in range(coin, amount + 1):
            if dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin
    
    if dp[amount] == float('inf'):
        return -1, []
    
    result = []
    while amount > 0:
        coin = coin_used[amount]
        result.append(coin)
        amount -= coin
    
    return dp[-1], result

def empirical_analysis():
    test_cases = [
        (8, [8], "Best Case: Single coin matches amount"),
        (250, [70, 5, 20], "Average Case: Multiple coins needed"),
        (1000, [1, 3, 4], "Worst Case: Large amount with small denominations"),
    ]
    
    print("Empirical Analysis of Coin Change Algorithm\n")
    for amount, coins, description in test_cases:
        start_time = time.time()
        min_coins, coins_used = coin_change(amount, coins)
        end_time = time.time()
        
        print(f"{description}")
        print(f"Amount: {amount}, Coins: {coins}")
        print(f"Minimum Coins Needed: {min_coins}")
        print(f"Coins Used: {coins_used}")
        print(f"Execution Time: {end_time - start_time:.6f} seconds")
        print("-" * 50)

def main():
    empirical_analysis()

if __name__ == "__main__":
    main()
