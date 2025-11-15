def coin_change_greedy(coins, amount):
    coins.sort(reverse=True) # Use largest coins first
    count = 0
    for coin in coins:
        while amount >= coin:
            amount -= coin
            count += 1
    return count if amount == 0 else -1

# Works for US system
print(coin_change_greedy([1, 5, 10, 25], 36)) # Output: 3 (25 + 10 + 1)