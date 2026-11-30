class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        stringLen = len(s)
       
        # bottom up 1d dp
        dp = [False] * (stringLen + 1)
        dp[stringLen] = True

        # countdown from strlen, to 0, by 1
        for i in range(stringLen - 1, -1, -1):

            for word in wordDict:
                # compute len first to eliminate excess word comparisons
                if len(s[i:len(word) + i]) == len(word):
                    # print(word)

                    # now actually check if word matches
                    if (word == s[i:len(word) + i]):
                        if (dp[len(word) + i]):
                            dp[i] = True
                            break

        # print(i)
        # print(dp)
        # we just infer that by reaching the beginning from the end, that we can reach the end from the beginning
        return dp[0]