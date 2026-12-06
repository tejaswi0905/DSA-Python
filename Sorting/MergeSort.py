# The very first stage is if we have two sorted arrays, then we need to merge them and create a sorted array.
# arr1 = [2, 5, 7, 12, 20, 24, 29]
# arr2 = [6, 9, 10, 14, 15, 19]
# def merge_sorted_arrays(arr1, arr2):
#     n = len(arr1)
#     m = len(arr2)

#     merged_array = []
#     i, j, k = 0, 0, 0
#     while (i < n and j < m):
#         if arr1[i] < arr2[j]:
#             merged_array.append(arr1[i])
#             i += 1
#         else:
#             merged_array.append(arr2[j])
#             j += 1
#         k += 1
#     while (i < n):
#         merged_array.append(arr1[i])
#         i += 1
#         k += 1
#     while (j < m):
#         merged_array.append(arr2[j])
#         j += 1
#         k += 1
#     return merged_array

# arr1 = [2, 5, 7, 12, 20, 24, 29]

# arr2 = [6, 9, 10, 14, 15, 19]

# print(merge_sorted_arrays(arr1, arr2))

# #I think the next part is merging two sorted parts in the same array, let us say we have an array
# # arr = [8, 1, 3, 6, 11, 2, 4, 9, 7, 6], Here from 3, 6, 11 and 2, 4, 9 are sorted parts of the arr.
# # Now after sorting these parts we get arr = [8, 1, 2, 3, 4, 6, 9, 11, 7, 6].

# def merge_in_array(arr, l, y, r):
#     c = [0] * (r-l + 1)
#     i = l
#     j = y
#     k = 0
#     while (i < y and j <= r):
#         if arr[i] < arr[j]:
#             c[k] = arr[i]
#             i += 1
#             k += 1
#         else:
#             c[k] = arr[j]
#             j += 1
#             k += 1
#     while (i < y):
#         c[k] = arr[i]
#         i += 1
#         k += 1
#     while (j <= r):
#         c[k] = arr[j]
#         j += 1
#         k += 1

#     for i in range(l, r + 1):
#         arr[i] = c[i - l]
#     return arr


# arr = [8, 1, 3, 6, 11, 2, 4, 9, 7, 6]
# # print(merge_in_array(arr, 2, 5,7))

# # Now finally mergeSort algorithm which uses the mergeing two sorted parts of the array, now the merge step and the merge_array function should go hand in hand, since we are using l to y - 1, and y to r in the merge_array function, our mid will be y and the merge step will be, merge(l, mid) and merge(mid + 1, r) and the merge_array will be merge_array(arr, l, mid + 1, r)


# def merge_sort(arr):
#     def merge(arr, l, r):
#         if (l == r):
#             return
#         mid = (l + r) // 2
#         merge(arr, l, mid)
#         merge(arr, mid + 1, r)
#         merge_in_array(arr, l, mid + 1, r)
#     l = 0
#     r = len(arr) - 1
#     merge(arr, l, r)
#     return arr


# print(merge_sort(arr))


# def count_pairs(arr, l, y, r):
#     answer = 0
#     i = 0
#     j = y
#     while (i < y) and (j <= r):
#         if arr[i] > arr[j]:
#             answer += y - i
#             j += 1
#         else:
#             i += 1
#     return answer


# nums = [10, 3, 8, 15, 6, 12, 2, 18, 7, 1]


# def count_of_inversion(arr):
#     def count_pairs(arr, l, y, r):
#         answer = 0
#         i = l
#         j = y
#         while (i < y) and (j <= r):
#             if arr[i] > arr[j]:
#                 answer += y - i
#                 j += 1
#             else:
#                 i += 1
#         return answer

#     def merge(arr, l, r):
#         if (l == r):
#             return 0
#         mid = (l + r) // 2
#         left_count = merge(arr, l, mid)
#         right_count = merge(arr, mid + 1, r)
#         l_and_r = count_pairs(arr, l, mid + 1, r)
#         merge_in_array(arr, l, mid + 1, r)
#         return left_count + right_count + l_and_r
#     l = 0
#     r = len(arr) - 1
#     answer = merge(arr, l, r)
#     return answer


# print(count_of_inversion(nums))


# arr1 = [2, 5, 7, 12, 20, 24, 29]
# arr2 = [5, 6, 9, 10, 14, 15, 19]


# def merge_sorted_arrays(arr1, arr2):
#     n1 = len(arr1)
#     n2 = len(arr2)
#     c = [None]*(n1 + n2)
#     i = 0
#     j = 0
#     k = 0

#     while i < n1 and j < n2:
#         if arr1[i] < arr2[j]:
#             c[k] = arr1[i]
#             i += 1
#         else:
#             c[k] = arr2[j]
#             j += 1
#         k += 1

#     while i < n1:
#         c[k] = arr1[i]
#         i += 1
#         k += 1
#     while j < n2:
#         c[k] = arr2[j]
#         j += 1
#         k += 1
#     return c


# arr = [8, 1, 3, 6, 11, 2, 4, 9, 7, 6]

# # The first sorted part is from l to m, and then the next sorted part is m + 1 to r


# def merge_in_array(arr, l, m, r):
#     i = l
#     j = m + 1
#     c = [None]*(r - l + 1)
#     k = 0

#     while i <= m and j <= r:
#         if arr[i] < arr[j]:
#             c[k] = arr[i]
#             i += 1
#         else:
#             c[k] = arr[j]
#             j += 1
#         k += 1

#     while i <= m:
#         c[k] = arr[i]
#         i += 1
#         k += 1

#     while j <= r:
#         c[k] = arr[j]
#         j += 1
#         k += 1

#     for idx in range(l, r + 1):
#         arr[idx] = c[idx - l]
#     return arr


# def merge_sort(arr):
#     def merge(arr, l, r):
#         if l == r:
#             return
#         m = (l + r)//2
#         merge(arr, l, m)
#         merge(arr, m + 1, r)
#         merge_in_array(arr, l, m, r)

#     l = 0
#     r = len(arr) - 1
#     merge(arr, l, r)
#     return arr


# # the arr is sorted from l to m and then m + 1 to r
# def count_inversions(arr, l, m, r):
#     i = l
#     j = m + 1
#     count = 0
#     while i <= m and j <= r:
#         if arr[i] > arr[j]:
#             count += (m - i + 1)
#             j += 1
#         else:
#             i += 1
#     return count


# def count_pairs(arr):
#     def merge(arr, l, r):
#         if l == r:
#             return 0

#         m = (l + r)//2
#         count_left = merge(arr, l, m)
#         count_right = merge(arr, m + 1, r)
#         count_whole = count_inversions(arr, l, m, r)
#         merge_in_array(arr, l, m, r)
#         return count_left + count_right + count_whole

#     l = 0
#     r = len(arr) - 1
#     return merge(arr, l, r)


# nums = [10, 3, 8, 15, 6, 12, 2, 18, 7, 1]

# print(count_pairs(nums))


# def digit_sum(n):
#     ans = 0
#     while n > 0:
#         ans += n % 10
#         n = n // 10
#     return ans


# def merge_in_array(arr, l, m, r):
#     i = l
#     j = m + 1
#     c = [None]*(r - l + 1)
#     k = 0

#     while i <= m and j <= r:
#         numi = arr[i]
#         numj = arr[j]
#         digit_sum_i = digit_sum(numi)
#         digit_sum_j = digit_sum(numj)
#         if digit_sum_i < digit_sum_j:
#             c[k] = numi
#             i += 1

#         elif digit_sum_i == digit_sum_j:
#             if numi < numj:
#                 c[k] = numi
#                 i += 1
#             else:
#                 c[k] = numj
#                 j += 1
#         else:
#             c[k] = arr[j]
#             j += 1
#         k += 1

#     while i <= m:
#         c[k] = arr[i]
#         i += 1
#         k += 1

#     while j <= r:
#         c[k] = arr[j]
#         j += 1
#         k += 1

#     for idx in range(l, r + 1):
#         arr[idx] = c[idx - l]
#     return arr


# def merge_sort(arr):
#     def merge(arr, l, r):
#         if l == r:
#             return
#         m = (l + r)//2
#         merge(arr, l, m)
#         merge(arr, m + 1, r)
#         merge_in_array(arr, l, m, r)

#     l = 0
#     r = len(arr) - 1
#     merge(arr, l, r)
#     return arr

arr = [8, 1, 3, 6, 11, 2, 4, 9, 7, 6]


# arr = [1, 3, 6, 8, 11, 2, 4, 6, 7, 9]


def digit_sum(n):
    ans = 0
    while n > 0:
        ans += n % 10
        n = n//10
    return ans


def merge_in_array(arr, l, m, r):
    # the arr is sored from l to m, and m + 1 to r
    c = [None]*(r - l + 1)
    i = l
    j = m + 1
    k = 0

    while i <= m and j <= r:
        ni = arr[i]
        nj = arr[j]

        dni = digit_sum(ni)
        dnj = digit_sum(nj)

        if dni < dnj:
            c[k] = arr[i]
            i += 1
            k += 1
        elif dni == dnj:
            if ni < nj:
                c[k] = arr[i]
                i += 1
                k += 1
            else:
                c[k] = arr[j]
                j += 1
                k += 1
        else:
            c[k] = arr[j]
            j += 1
            k += 1

    while i <= m:
        c[k] = arr[i]
        i += 1
        k += 1
    while j <= r:
        c[k] = arr[j]
        j += 1
        k += 1

    for idx in range(l, r + 1):
        arr[idx] = c[idx - l]


def merge_sort(arr):
    def merge(arr, l, r):
        if r == l:
            return

        m = (l + r)//2
        merge(arr, l, m)
        merge(arr, m + 1, r)
        merge_in_array(arr, l, m, r)

    l = 0
    r = len(arr) - 1
    merge(arr, l, r)
    return arr


print(merge_sort(arr))
