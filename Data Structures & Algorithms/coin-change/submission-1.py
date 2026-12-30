class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        INF= amount+1
        min_coins = [0] + [INF]*amount
        for target in range(1,amount+1):
            for coin in coins:
                if coin<=target and min_coins[target-coin]+1<min_coins[target]:
                    min_coins[target] = min_coins[target-coin]+1
        return min_coins[amount] if min_coins[amount] != INF else -1