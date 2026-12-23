class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:
        ans = []
        for i in range(len(cost)):
            if i == 0:
                ans.append(cost[i])
            elif cost[i] > ans[i-1]:
                ans.append(ans[i-1])
            else:
                ans.append(cost[i])
        return ans            
