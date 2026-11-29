# 2185. Counting Words With a Given Prefix (Easy)
# https://leetcode.com/problems/counting-words-with-a-given-prefix/

# You are given an array of strings words and a string pref.
#
# Return the number of strings in words that contain pref as a prefix.
#
# A prefix of a string s is any leading contiguous substring of s.
#
#
# Example 1:
#
# Input: words = ["pay","attention","practice","attend"], pref = "at"
# Output: 2
# Explanation: The 2 strings that contain "at" as a prefix are: "attention" and "attend".
#
# Example 2:
#
# Input: words = ["leetcode","win","loops","success"], pref = "code"
# Output: 0
# Explanation: There are no strings that contain "code" as a prefix.
#
#
# Constraints:
#
# 	- 1 <= words.length <= 100
# 	- 1 <= words[i].length, pref.length <= 100
# 	- words[i] and pref consist of lowercase English letters.


# BRUTE FORCE APPROACH
# for every word compare it char by char with pref
# if word is shorter than pref it can't have pref as prefix
# TC: O(n * m) where m = len(pref), SC: O(1)

def prefixCountBrute(words, pref):
    count = 0
    for word in words:
        if len(word) < len(pref):
            continue
        match = True
        for i in range(len(pref)):
            if word[i] != pref[i]:
                match = False
                break
        if match:
            count += 1
    return count


# OPTIMAL APPROACH
# same idea but using startswith, which does the comparison for us
# can't really do better since we have to look at every word at least once
# TC: O(n * m), SC: O(1)

def prefixCount(words, pref):
    return sum(1 for word in words if word.startswith(pref))


print(prefixCountBrute(["pay", "attention", "practice", "attend"], "at"))  # 2
print(prefixCountBrute(["leetcode", "win", "loops", "success"], "code"))  # 0
print(prefixCount(["pay", "attention", "practice", "attend"], "at"))  # 2
print(prefixCount(["leetcode", "win", "loops", "success"], "code"))  # 0
