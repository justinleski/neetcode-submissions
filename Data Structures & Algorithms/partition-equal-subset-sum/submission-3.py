class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        # target can be formed using sum of nums
        target = sum(nums)

        # cannot divide uneven numbers into two subsets
        if target % 2 != 0:
            return False

        # dp represents up to target numbers, 0-idxed
        # dp = [False] * (target // 2 + 1)
        # dp[0] = True

        # 2d dp only for memoization, tabulation for 1d
        t = target // 2
        dp = [[None] * (t + 1) for _ in range(len(nums))]

        def memo(i, rem):

            if rem == 0:
                return True

            elif rem < 0 or i >= len(nums):
                return False

            elif dp[i][rem] is not None:
                return dp[i][rem]

            # if one branch true, then we consider that
            first = memo(i + 1, rem)
            second = memo(i + 1, rem - nums[i])
            dp[i][rem] = first or second

            return dp[i][rem]

        # main
        m = memo(0, t)


        return m











        # for i in range(len(nums)):

        #     for j in range(len(nums)):

        #         # skip itself
        #         if nums[i] == nums[j]:
        #             continue

            
