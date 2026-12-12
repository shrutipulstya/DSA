# 3678. Smallest Absent Positive Greater Than Average (Easy)
# https://leetcode.com/problems/smallest-absent-positive-greater-than-average/

# You are given an integer array nums.
#
# Return the smallest absent positive integer in nums such that it is strictly greater than the average of all elements in nums.
# The average of an array is defined as the sum of all its elements divided by the number of elements.
#
# Example 1:
#
# Input: nums = [3,5]
#
# Output: 6
#
# Explanation:
#
# 	- The average of nums is (3 + 5) / 2 = 8 / 2 = 4.
# 	- The smallest absent positive integer greater than 4 is 6.
#
# Example 2:
#
# Input: nums = [-1,1,2]
#
# Output: 3
#
# Explanation:
#
# 	- ​​​​​​​The average of nums is (-1 + 1 + 2) / 3 = 2 / 3 = 0.667.
# 	- The smallest absent positive integer greater than 0.667 is 3.
#
# Example 3:
#
# Input: nums = [4,-1]
#
# Output: 2
#
# Explanation:
#
# 	- The average of nums is (4 + (-1)) / 2 = 3 / 2 = 1.50.
# 	- The smallest absent positive integer greater than 1.50 is 2.
#
#
# Constraints:
#
# 	- 1 <= nums.length <= 100
# 	- -100 <= nums[i] <= 100​​​​​​​


# x > sum / n is same as x * n > sum, so we can avoid floats completely
# smallest integer strictly greater than sum / n is (sum // n) + 1
# (// floors even for negatives, so this works for negative sums too)
# answer also has to be positive -> start from max(1, sum // n + 1)


# BRUTE FORCE APPROACH
# start from 1, skip anything not > average, and check if it's in nums
# by scanning the whole list every time
# TC: O(n * (n + range)), SC: O(1)

def smallestAbsentBrute(nums):
    total = sum(nums)
    n = len(nums)
    x = 1
    while True:
        if x * n > total and x not in nums:
            return x
        x += 1


# OPTIMAL APPROACH
# jump straight to the first candidate and use a set for O(1) lookups
# at most n numbers can be "present", so we check at most n + 1 candidates
# TC: O(n), SC: O(n)

def smallestAbsent(nums):
    present = set(nums)
    x = max(1, sum(nums) // len(nums) + 1)
    while x in present:
        x += 1
    return x


print(smallestAbsentBrute([3, 5]))  # 6
print(smallestAbsentBrute([-1, 1, 2]))  # 3
print(smallestAbsentBrute([4, -1]))  # 2
print(smallestAbsent([3, 5]))  # 6
print(smallestAbsent([-1, 1, 2]))  # 3
print(smallestAbsent([4, -1]))  # 2
