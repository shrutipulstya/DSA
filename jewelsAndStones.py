# 771. Jewels and Stones (Easy)
# https://leetcode.com/problems/jewels-and-stones/

# You're given strings jewels representing the types of stones that are jewels, and stones representing the stones you have. Each character in stones is a type of stone you have. You want to know how many of the stones you have are also jewels.
#
# Letters are case sensitive, so "a" is considered a different type of stone from "A".
#
#
# Example 1:
# Input: jewels = "aA", stones = "aAAbbbb"
# Output: 3
# Example 2:
# Input: jewels = "z", stones = "ZZ"
# Output: 0
#
#
# Constraints:
#
# 	- 1 <= jewels.length, stones.length <= 50
# 	- jewels and stones consist of only English letters.
# 	- All the characters of jewels are unique.


# BRUTE FORCE APPROACH
# for every stone, go through all jewels and check if it matches any
# TC: O(n * m) where n = len(stones), m = len(jewels), SC: O(1)

def numJewelsInStonesBrute(jewels, stones):
    count = 0
    for s in stones:
        for j in jewels:
            if s == j:
                count += 1
                break
    return count


# OPTIMAL APPROACH
# put jewels in a set so checking "is this stone a jewel" is O(1)
# then one pass over stones
# TC: O(n + m), SC: O(m) for the set

def numJewelsInStones(jewels, stones):
    jewelSet = set(jewels)
    count = 0
    for s in stones:
        if s in jewelSet:
            count += 1
    return count


print(numJewelsInStonesBrute("aA", "aAAbbbb"))  # 3
print(numJewelsInStonesBrute("z", "ZZ"))  # 0
print(numJewelsInStones("aA", "aAAbbbb"))  # 3
print(numJewelsInStones("z", "ZZ"))  # 0
