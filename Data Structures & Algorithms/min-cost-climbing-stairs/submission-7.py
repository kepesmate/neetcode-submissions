class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        opt = []
        opt.append(0)
        opt.append(0)

        for i in range(2, len(cost) + 1):
            opt.append(min(cost[i-2] + opt[i-2], cost[i-1] + opt[i-1]))
        
        return opt[-1]
