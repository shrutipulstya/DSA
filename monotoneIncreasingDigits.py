# 738. Monotone Increasing Digits (Medium)
# https://leetcode.com/problems/monotone-increasing-digits/

# An integer has monotone increasing digits if and only if each pair of adjacent digits x and y satisfy x <= y.
#
# Given an integer n, return the largest number that is less than or equal to n with monotone increasing digits.
#
#
# Example 1:
#
# Input: n = 10
# Output: 9
#
# Example 2:
#
# Input: n = 1234
# Output: 1234
#
# Example 3:
#
# Input: n = 332
# Output: 299
#
#
# Constraints:
#
# 	- 0 <= n <= 10^9


# BRUTE FORCE APPROACH
# start from n and keep going down until we find a number whose digits
# never decrease left to right
# TC: O(n * d) in worst case (n can be 10^9 so this is way too slow), SC: O(d)

def isMonotone(x):
    s = str(x)
    for i in range(1, len(s)):
        if s[i - 1] > s[i]:
            return False
    return True


def monotoneIncreasingDigitsBrute(n):
    while not isMonotone(n):
        n -= 1
    return n


# OPTIMAL APPROACH (greedy)
# go right to left. whenever digit[i-1] > digit[i], we have to break here:
# reduce digit[i-1] by 1 and everything from i onwards becomes 9
# (9s give the largest possible number after the reduced digit)
# going right to left handles chains like 332 -> 329 -> 299
# TC: O(d), SC: O(d) where d = no. of digits

def monotoneIncreasingDigits(n):
    digits = list(str(n))
    mark = len(digits)  # everything from mark onwards becomes 9
    for i in range(len(digits) - 1, 0, -1):
        if digits[i - 1] > digits[i]:
            digits[i - 1] = str(int(digits[i - 1]) - 1)
            mark = i
    for i in range(mark, len(digits)):
        digits[i] = "9"
    return int("".join(digits))


print(monotoneIncreasingDigitsBrute(10))  # 9
print(monotoneIncreasingDigitsBrute(1234))  # 1234
print(monotoneIncreasingDigitsBrute(332))  # 299
print(monotoneIncreasingDigits(10))  # 9
print(monotoneIncreasingDigits(1234))  # 1234
print(monotoneIncreasingDigits(332))  # 299
