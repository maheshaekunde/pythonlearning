# # 1. Given an array of integers nums and an integer target,
# return indices of the two numbers such that they add up to target.
# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]

# nums = [2,7,11,15]
# target = 14
# class Solution:
#     def twosum(self, nums, target):
#         n = len(nums)
#         for i in range(n):
#             for j in range(i+1, n):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]
#         else:
#             print("Target is wrong!!")
#         print()
#
# obj = Solution()
# print(obj.twosum(nums, target))

# 2. Return a string of the words in reverse order concatenated by a single space.
# Input: s = "the sky is blue"
# Output: "blue is sky the"
# s = "the sky is blue"
#
# l = s.split()  #['the', 'sky', 'is', 'blue']
# print(" ".join(reversed(l)))  #blue is sky the
# # join will give output like-the sky is blue
# # reversed()- make string in reverse

# 3. Given an integer array nums, find a subarray that has the largest product (multiplication), and return the product (multiplication).
# Input: nums = [2,3,-2,4]
# Output: 12
# Explanation: [2,3] has the largest product 6.

# nums = [2,3,-2,4]
# output= 12
#
# class Solution:
#     def prod(self, nums, output):
#         n = len(nums)
#         for i in range(n):
#             for j in range(i+1, n):
#                 if nums[i] * nums[j] == output:
#                     return [i, j]
#         return []
#
# obj = Solution()
# print(obj.prod(nums, output))
# --------------------------------------------------------------------------------------
#3. Palindrome : Given an integer x, return true if x is a palindrome, and false otherwise.
# Solution 1:
# class Solution:
#     def isPalindrome(self, x):
#         if x < 0:
#             return False
#         original = x
#         reverse = 0
#         while x < 0:
#             reverse = reverse * 10 + x % 10
#             x = x // 10
#         return original == reverse
#
# obj = Solution()
# print(obj.isPalindrom(121))

# Solution2:
# def isPalindrome(x : int) -> bool:
#     return str(x) == str(x)[::-1]
# print(isPalindrome(121))
# -------------------------------------------------------------------------
# 4.Write a function to find the longest common prefix string amongst an array of strings.
# If there is no common prefix, return an empty string "".
# Example 1:
# Input: strs = ["flower","flow","flight"]
# Output: "fl"

# class Solution:
#     def longestCommonPrefix(self, strs):
#         if not strs:
#             return " "
#         strs.sort()     # Because sorting pushes similar prefixes together. If two strings are very different, they’ll be at the edges after sorting.
#         first = strs[0]  # after sorting, first will be the first word
#         last = strs[-1]   # after sorting, last will be the last word
#         i = 0
#         while i < len(first) and i < len(last) and first[i] == last[i]:
#             i = i+1
#         return first[:i]
#
# obj=Solution()
# print(obj.longestCommonPrefix())

# -------------------------------------------------------------------------------------------------
# 5. Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
#
# An input string is valid if:
# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.

# class Solution:
#     def isValid(self, s: str) -> bool:
#         stack = []
#         pair = {
#             ')' : '(',
#             ']' : '[',
#             '}' : '{'
#             }
#         for char in s:
#             if char in pair:
#                 if stack and stack[-1] == pair[char]:
#                     stack.pop()
#                 else:
#                     return False,
#             else:
#                 stack.append(char)
#         return not stack
#
# obj = Solution()
#
# print(obj.isValid("()"))      # True
# print(obj.isValid("()[]{}"))  # True
# print(obj.isValid("(]"))      # False
# print(obj.isValid("([)]"))    # False
# print(obj.isValid("{[]}"))   # True

# --------------------------------------------------------------------------













