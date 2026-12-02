class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return 1

        # each subsequence at least len 1, itself
        dp = [1] * (len(nums))
        #dp[len(nums)] = -1001 # this way our loop doesnt termnate early
        maxVal = -1001

        for i in range(len(nums)):

            maxSub = 0
            # scan back from curr pos-1
            for j in range(i-1, -1, -1):
                
                if nums[j] < nums[i] and maxSub < (dp[j] + dp[i]):
                    #dp[i] += dp[j]
                    maxSub = dp[i] + dp[j] # max sub we've seen so far
                  
            dp[i] = max(dp[i], maxSub)
               
            # check if the new resequencing has made a larger increasing subsequence
            #print(dp)
            if dp[i] > maxVal:
                maxVal = dp[i]

        return maxVal

        