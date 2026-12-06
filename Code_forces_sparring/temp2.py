# from collections import deque
# import math
# import heapq as hq
# import threading
# import sys
# input = sys.stdin.readline

# sys.setrecursionlimit(10**7)


# def print_adv(text, func, *args, **kwargs):
#     print(text, end=' ')
#     result = func(*args, **kwargs)
#     print(result)


# def ainp():
#     return list(map(int, input().split()))


# def iinp():
#     return int(input())


# def get_bits(num):
#     ans = []
#     for i in range(30):
#         if (1 << i & num) == 0:
#             ans.append(0)
#         else:
#             ans.append(1)
#     return ans


# def get_int(arr):
#     ans = 0
#     for i in range(len(arr)):
#         ans += (2**i) * arr[i]
#     return ans


# def get_highest_2_power_less_than_k(k):
#     num = None
#     i = 0
#     while (1 << i) <= k:
#         num = 1 << i
#         i += 1
#     return num


# def get_bit_count(num):
#     cnt = 0
#     while num > 0:
#         num = num >> 1
#         cnt += 1
#     return cnt


# def is_ith_bit_set(num, i):
#     return ((1 << i) & num) != 0


# def get_bit_freq(nums, k):
#     bf = [0] * k
#     for num in nums:
#         i = 0
#         while i < k:
#             if ((num >> i) & 1) == 1:
#                 bf[i] += 1
#             i += 1
#     return bf


# def xor_upto_n(n):
#     if n % 4 == 0:
#         return n
#     if n % 4 == 1:
#         return 1
#     if n % 4 == 2:
#         return n + 1
#     if n % 4 == 3:
#         return 0


# def get_xor_of_arr(arr):
#     ans = 0
#     for num in arr:
#         ans = ans ^ num
#     return ans


# def v2(num):
#     i = 0
#     while ((num >> i) & 1) == 0:
#         i += 1
#     return i


# def solve(n, w, w_arr, v_arr, k_arr):
#     special = [False]*n
#     for idx in k_arr:
#         special[idx - 1] = True
#     dp = []
#     for _ in range(n):
#         row = [None]*(w + 1)
#         dp.append(row)

#     def rec(i, rem_w):
#         if i == n:
#             return 0
#         if dp[i][rem_w] != None:
#             return dp[i][rem_w]

#         if special[i]:
#             if rem_w < w_arr[i]:
#                 dp[i][rem_w] = float("-inf")
#                 return dp[i][rem_w]
#             dp[i][rem_w] = v_arr[i] + rec(i + 1, rem_w - w_arr[i])
#             return dp[i][rem_w]
#         best = rec(i + 1, rem_w)
#         if rem_w >= w_arr[i]:
#             best = max(best, v_arr[i] + rec(i + 1, rem_w - w_arr[i]))
#         dp[i][rem_w] = best
#         return best
#     ans = rec(0, w)
#     if ans == float("-inf"):
#         return -1
#     return ans


# def main():
#     n, w = ainp()
#     w_arr = ainp()
#     v_arr = ainp()
#     k = iinp()
#     k_arr = ainp()
#     print(solve(n, w, w_arr, v_arr, k_arr))


# if __name__ == "__main__":
#     main()

