'''
LIS with both form 1 and form 2
'''


def lengthOfLIS_form1_raw(nums):
    n = len(nums)
    dp = [[-1]*n for _ in range(n)]

    def solve(curr, prev_idx):
        # Base case: reached the end of the array
        if curr == n:
            return 0

        if dp[curr][prev_idx] != -1:
            return dp[curr][prev_idx]

        # Choice 1: Skip the current element
        not_take = solve(curr + 1, prev_idx)

        # Choice 2: Take the current element (if strictly increasing)
        take = 0
        if prev_idx == -1 or nums[curr] > nums[prev_idx]:
            take = 1 + solve(curr + 1, curr)

        dp[curr][prev_idx] = max(take, not_take)

        return dp[curr][prev_idx]

    solve(0, -1)
    for row in dp:
        print(row)
    return max(dp[0])


def lengthOfLIS_form2_memo(nums):
    n = len(nums)
    dp = [-1] * n

    def solve(curr):
        if dp[curr] != -1:
            return dp[curr]

        max_len = 1
        for prev in range(curr):
            if nums[prev] < nums[curr]:
                max_len = max(max_len, 1 + solve(prev))

        dp[curr] = max_len
        return dp[curr]

    ans = float("-inf")
    for i in range(n):
        ans = max(ans, solve(i))
    print(dp)
    return ans


arr2 = [1, 3, 5, 4, 7]
arr3 = [1, 2, 3, 4, 2, 2, 2]

print(lengthOfLIS_form2_memo(arr2))
print(lengthOfLIS_form2_memo(arr3))
