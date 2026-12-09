# 1200. Minimum Absolute Difference (Easy)
# https://leetcode.com/problems/minimum-absolute-difference/

# Given an array of distinct integers arr, find all pairs of elements with the minimum absolute difference of any two elements.
#
# Return a list of pairs in ascending order(with respect to pairs), each pair [a, b] follows
#
# 	- a, b are from arr
# 	- a < b
# 	- b - a equals to the minimum absolute difference of any two elements in arr
#
#
# Example 1:
#
# Input: arr = [4,2,1,3]
# Output: [[1,2],[2,3],[3,4]]
# Explanation: The minimum absolute difference is 1. List all pairs with difference equal to 1 in ascending order.
#
# Example 2:
#
# Input: arr = [1,3,6,10,15]
# Output: [[1,3]]
#
# Example 3:
#
# Input: arr = [3,8,-10,23,19,-4,-14,27]
# Output: [[-14,-10],[19,23],[23,27]]
#
#
# Constraints:
#
# 	- 2 <= arr.length <= 10^5
# 	- -10^6 <= arr[i] <= 10^6


# BRUTE FORCE APPROACH
# check every pair, first pass to find the min diff,
# second pass to collect all pairs with that diff, then sort them
# TC: O(n^2), SC: O(no. of pairs)

def minimumAbsDifferenceBrute(arr):
    n = len(arr)
    minDiff = float("inf")
    for i in range(n):
        for j in range(i + 1, n):
            minDiff = min(minDiff, abs(arr[i] - arr[j]))

    res = []
    for i in range(n):
        for j in range(i + 1, n):
            if abs(arr[i] - arr[j]) == minDiff:
                res.append(sorted([arr[i], arr[j]]))
    res.sort()
    return res


# OPTIMAL APPROACH
# after sorting, the closest pair is always next to each other
# (anything further away has a bigger gap), so only check neighbours
# one pass: if smaller diff found -> reset the list, if equal -> add to it
# pairs come out already in ascending order since array is sorted
# TC: O(n log n) for sorting, SC: O(1) apart from output

def minimumAbsDifference(arr):
    arr.sort()
    minDiff = float("inf")
    res = []
    for i in range(1, len(arr)):
        diff = arr[i] - arr[i - 1]
        if diff < minDiff:
            minDiff = diff
            res = [[arr[i - 1], arr[i]]]
        elif diff == minDiff:
            res.append([arr[i - 1], arr[i]])
    return res


print(minimumAbsDifferenceBrute([4, 2, 1, 3]))  # [[1,2],[2,3],[3,4]]
print(minimumAbsDifferenceBrute([1, 3, 6, 10, 15]))  # [[1,3]]
print(minimumAbsDifferenceBrute([3, 8, -10, 23, 19, -4, -14, 27]))  # [[-14,-10],[19,23],[23,27]]
print(minimumAbsDifference([4, 2, 1, 3]))  # [[1,2],[2,3],[3,4]]
print(minimumAbsDifference([1, 3, 6, 10, 15]))  # [[1,3]]
print(minimumAbsDifference([3, 8, -10, 23, 19, -4, -14, 27]))  # [[-14,-10],[19,23],[23,27]]
