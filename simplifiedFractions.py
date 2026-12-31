# 1447. Simplified Fractions (Medium)
# https://leetcode.com/problems/simplified-fractions/

# Given an integer n, return a list of all simplified fractions between 0 and 1 (exclusive) such that the denominator is less-than-or-equal-to n. You can return the answer in any order.
#
#
# Example 1:
#
# Input: n = 2
# Output: ["1/2"]
# Explanation: "1/2" is the only unique fraction with a denominator less-than-or-equal-to 2.
#
# Example 2:
#
# Input: n = 3
# Output: ["1/2","1/3","2/3"]
#
# Example 3:
#
# Input: n = 4
# Output: ["1/2","1/3","1/4","2/3","3/4"]
# Explanation: "2/4" is not a simplified fraction because it can be simplified to "1/2".
#
#
# Constraints:
#
# 	- 1 <= n <= 100


from math import gcd


# BRUTE FORCE APPROACH
# make every fraction a/b with 1 <= a < b <= n, reduce it by dividing
# both by their gcd, and put the reduced form in a set to drop duplicates
# (2/4 and 1/2 both become "1/2")
# TC: O(n^2 log n), SC: O(n^2) for the set

def simplifiedFractionsBrute(n):
    seen = set()
    for b in range(2, n + 1):
        for a in range(1, b):
            g = gcd(a, b)
            seen.add(f"{a // g}/{b // g}")
    return list(seen)


# OPTIMAL APPROACH
# a/b is already in simplest form exactly when gcd(a, b) == 1
# so just skip the ones that aren't, no set or reducing needed
# every reduced fraction shows up exactly once this way
# TC: O(n^2 log n), SC: O(1) apart from output

def simplifiedFractions(n):
    res = []
    for b in range(2, n + 1):
        for a in range(1, b):
            if gcd(a, b) == 1:
                res.append(f"{a}/{b}")
    return res


print(sorted(simplifiedFractionsBrute(2)))  # ["1/2"]
print(sorted(simplifiedFractionsBrute(3)))  # ["1/2","1/3","2/3"]
print(sorted(simplifiedFractionsBrute(4)))  # ["1/2","1/3","1/4","2/3","3/4"]
print(sorted(simplifiedFractions(2)))  # ["1/2"]
print(sorted(simplifiedFractions(3)))  # ["1/2","1/3","2/3"]
print(sorted(simplifiedFractions(4)))  # ["1/2","1/3","1/4","2/3","3/4"]
