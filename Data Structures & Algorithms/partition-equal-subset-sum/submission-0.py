class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        total = sum(nums)

        if total % 2 != 0:
            return False
        
        target = total // 2

        dp = {0}

        for num in nums:
            next_dp = set(dp)

            for val in dp:
                if val + num <= target:
                    next_dp.add(val + num)
            
            dp = next_dp

            if target in dp:
                return True
        
        return False
