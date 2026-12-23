class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
        dp = [0] * len(nums)
        dp[0] = nums[0] # choose to rob first house
        dp[1] = max(dp[0], nums[1]) # takes the best out of skipping first house and robbing 2nd house or robbing 1st hour
        for i in range(2, len(nums)):
            dp[i] = max(dp[i - 1], dp[i-2] + nums[i])
        
        return dp[-1]