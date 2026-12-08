# 2447. Number of Subarrays With GCD Equal to K (Medium)
# https://leetcode.com/problems/number-of-subarrays-with-gcd-equal-to-k/

# Given an integer array nums and an integer k, return the number of subarrays of nums where the greatest common divisor of the subarray's elements is k.
#
# A subarray is a contiguous non-empty sequence of elements within an array.
#
# The greatest common divisor of an array is the largest integer that evenly divides all the array elements.
#
#
# Example 1:
#
# Input: nums = [9,3,1,2,6,3], k = 3
# Output: 4
# Explanation: The subarrays of nums where 3 is the greatest common divisor of all the subarray's elements are:
# - [9,3,1,2,6,3]
# - [9,3,1,2,6,3]
# - [9,3,1,2,6,3]
# - [9,3,1,2,6,3]
#
# Example 2:
#
# Input: nums = [4], k = 7
# Output: 0
# Explanation: There are no subarrays of nums where 7 is the greatest common divisor of all the subarray's elements.
#
#
# Constraints:
#
# 	- 1 <= nums.length <= 1000
# 	- 1 <= nums[i], k <= 10^9


from math import gcd


# BRUTE FORCE APPROACH
# fix start i, keep extending end j and keep a running gcd
# gcd(a, b, c) = gcd(gcd(a, b), c) so no need to recompute from scratch
# gcd can only go down as we extend, so once it's not divisible by k
# it never will be again -> break early
# TC: O(n^2 * log(max)), SC: O(1)

def subarrayGCDBrute(nums, k):
    count = 0
    n = len(nums)
    for i in range(n):
        g = 0
        for j in range(i, n):
            g = gcd(g, nums[j])
            if g % k != 0:
                break
            if g == k:
                count += 1
    return count


# OPTIMAL APPROACH
# for subarrays ending at index j, there are only O(log(max)) different gcd values
# (every time the gcd changes it at least halves)
# so keep a dict {gcd value: no. of subarrays ending at j with that gcd}
# and build the next one from the previous one
# TC: O(n * log(max)^2), SC: O(log(max))

def subarrayGCD(nums, k):
    count = 0
    prev = {}
    for x in nums:
        cur = {x: 1}
        for g, c in prev.items():
            ng = gcd(g, x)
            cur[ng] = cur.get(ng, 0) + c
        count += cur.get(k, 0)
        prev = cur
    return count


print(subarrayGCDBrute([9, 3, 1, 2, 6, 3], 3))  # 4
print(subarrayGCDBrute([4], 7))  # 0
print(subarrayGCD([9, 3, 1, 2, 6, 3], 3))  # 4
print(subarrayGCD([4], 7))  # 0
