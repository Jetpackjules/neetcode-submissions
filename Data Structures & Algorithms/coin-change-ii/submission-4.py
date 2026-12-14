class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        memo = {}
        def dp(curr: int, index: int):
            if curr == amount:
                return  1
            elif curr > amount:
                return 0
            else:
                key = (curr, index)
                if key in memo:
                    return memo[key]
                ways = 0
                for i in range(index,n):
                    ways += dp(curr+coins[i], i)
                memo[key] = ways
                
                return ways

        
        return dp(0,0)
                