# 2544. Alternating Digit Sum (Easy)
# https://leetcode.com/problems/alternating-digit-sum/

# You are given a positive integer n. Each digit of n has a sign according to the following rules:
#
# 	- The most significant digit is assigned a positive sign.
# 	- Each other digit has an opposite sign to its adjacent digits.
#
# Return the sum of all digits with their corresponding sign.
#
#
# Example 1:
#
# Input: n = 521
# Output: 4
# Explanation: (+5) + (-2) + (+1) = 4.
#
# Example 2:
#
# Input: n = 111
# Output: 1
# Explanation: (+1) + (-1) + (+1) = 1.
#
# Example 3:
#
# Input: n = 886996
# Output: 0
# Explanation: (+8) + (-8) + (+6) + (-9) + (+9) + (-6) = 0.
#
#
# Constraints:
#
# 	- 1 <= n <= 10^9


# BRUTE FORCE APPROACH
# convert number to string so we can go left to right
# even index -> +, odd index -> -
# TC: O(d) where d = no. of digits, SC: O(d) for the string

def alternateDigitSumBrute(n):
    s = str(n)
    total = 0
    for i in range(len(s)):
        if i % 2 == 0:
            total += int(s[i])
        else:
            total -= int(s[i])
    return total


# OPTIMAL APPROACH
# no string, take digits from the right using % 10
# give the last digit +, flip sign every step
# but the FIRST digit has to be +, so if no. of digits is even
# the whole sign is flipped -> just negate the answer at the end
# TC: O(d), SC: O(1)

def alternateDigitSum(n):
    total = 0
    sign = 1
    while n > 0:
        total += sign * (n % 10)
        sign = -sign
        n //= 10
    # after loop sign is -1 if odd no. of digits, +1 if even
    return total if sign == -1 else -total


print(alternateDigitSumBrute(521))  # 4
print(alternateDigitSumBrute(111))  # 1
print(alternateDigitSumBrute(886996))  # 0
print(alternateDigitSum(521))  # 4
print(alternateDigitSum(111))  # 1
print(alternateDigitSum(886996))  # 0
