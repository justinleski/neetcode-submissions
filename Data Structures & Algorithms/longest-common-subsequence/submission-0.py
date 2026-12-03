class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        # 0 padding useful for tabulation, not memo
        # -1 indicates unvisited, not 0 since 0 is valid subsq len
        dp = [[-1] * (len(text2)) for _ in range(len(text1))]
       
        

        def memo(i,j):

            if i >= len(text1) or j >= len(text2):
                return 0 # 0 more common characters we can find
                
            # i.e. if we've visited this before, dont recompute
            if dp[i][j] != -1:
                return dp[i][j]

            #
            elif text1[i] == text2[j]:
                dp[i][j] = 1 + memo(i+1, j+1)
                # we found match, dont need to keep exploring row
                # TODO: i dont think were assigning right here
            else:
                
                temp1 = memo(i+1, j)
                temp2 = memo(i, j+1)

                dp[i][j] = max(temp1,temp2)
       

            # if j + 1 < len(text2):
            #     memo(i, j + 1)
            #     # dp[i][j]

            # if i + 1 < len(text1):
            #     # j = 0 # every time we start on new row, go back to first col
            #     memo(i + 1, j)

            # # once we reach an i out of range, we're done
            return dp[i][j]

        # suffix based dp
        return memo(0, 0)
      