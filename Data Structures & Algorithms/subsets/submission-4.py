class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []

        for i in range(2 << (n - 1)):
            curr = []
            for k in range(n):
                if (i >> k) % 2 == 1:
                    curr.append(nums[k])
            res.append(curr)
        
        return res
