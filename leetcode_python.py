# 1. Concatenation of Array

# Given an integer array nums of length n, you want to create an array ans of length 2n 
# where ans[i] == nums[i] and ans[i + n] == nums[i] for 0 <= i < n (0-indexed).

# Specifically, ans is the concatenation of two nums arrays

# Return the array ans.

class Solution:
    def getConcatenation(self, nums):
        return nums + nums

# 2. Smallest Stable Index 2

# You are given an integer array nums of length n and an integer k.

# For each index i, define its instability score as max(nums[0..i]) - min(nums[i..n - 1]).

# In other words:

# max(nums[0..i]) is the largest value among the elements from index 0 to index i.
# min(nums[i..n - 1]) is the smallest value among the elements from index i to index n - 1.
# An index i is called stable if its instability score is less than or equal to k.

# Return the smallest stable index. If no such index exists, return -1

class Solution:
    def firstStableIndex(self, nums, k):
        n = len(nums)

        suffix_min = [0] * n
        suffix_min[n - 1] = nums[n - 1]

        for i in range(n - 2, -1, -1):
            suffix_min[i] = min(nums[i], suffix_min[i + 1])

        prefix_max = nums[0]

        for i in range(n):
            prefix_max = max(prefix_max, nums[i])

            if prefix_max - suffix_min[i] <= k:
                return i

        return -1

# 3. Distinct Subsequences

# Given two strings s and t, return the number of distinct subsequences of s which equals t.

# The test cases are generated so that the answer fits on a 32-bit signed integer.

class Solution:
    def numDistinct(self, s, t):
        m = len(s)
        n = len(t)

        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Empty string can be formed in one way
        for i in range(m + 1):
            dp[i][0] = 1

        for i in range(1, m + 1):
            for j in range(1, n + 1):

                if s[i - 1] == t[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
                else:
                    dp[i][j] = dp[i - 1][j]

        return dp[m][n]
# Given n points on a 1-D plane, where the ith point (from 0 to n-1) is at x = i, find the number of ways
# we can draw exactly k non-overlapping line segments such that each segment covers two or more points.
# The endpoints of each segment must have integral coordinates. The k line segments do not have to cover all n points,
# and they are allowed to share endpoints.

# Return the number of ways we can draw k non-overlapping line segments. Since this number can be huge, return it modulo 109 + 7.
        
class Solution:    
    def numberOfSets(self, n, k):        
        MOD = 10**9 + 7        
        
        N = n + k - 1        
        r = 2 * k        
        ans = 1        
        for i in range(1, r + 1):            
            ans = ans * (N - r + i) // i

# You are given a string s that contains some bracket pairs, with each pair containing a non-empty key.

# For example, in the string "(name)is(age)yearsold", there are two bracket pairs that contain the keys "name" and "age".
# You know the values of a wide range of keys. This is represented by a 2D string array knowledge where 
# each knowledge[i] = [keyi, valuei] indicates that key keyi has a value of valuei.

# You are tasked to evaluate all of the bracket pairs. When you evaluate a bracket pair that contains some key keyi, you will:

# Replace keyi and the bracket pair with the key's corresponding valuei.
# If you do not know the value of the key, you will replace keyi and the bracket pair with a question mark "?" (without the quotation marks).
# Each key will appear at most once in your knowledge. There will not be any nested brackets in s.

# Return the resulting string after evaluating all of the bracket pairs.
 class Solution:
    def evaluate(self, s, knowledge):
        mp = dict(knowledge)
        ans = []
        i = 0

        while i < len(s):
            if s[i] == '(':
                j = s.index(')', i)
                key = s[i + 1:j]
                ans.append(mp.get(key, '?'))
                i = j + 1
            else:
                ans.append(s[i])
                i += 1

        return ''.join(ans)     

# You are given a string s that consists of lower case English letters and brackets.

# Reverse the strings in each pair of matching parentheses, starting from the innermost one.

# Your result should not contain any brackets.

class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack = []

        for ch in s:
            if ch == ')':
                temp = []

                while stack[-1] != '(':
                    temp.append(stack.pop())

                stack.pop()  # remove '('

                stack.extend(temp)

            elif ch == '(':
                stack.append(ch)

            else:
                stack.append(ch)

        return ''.join(stack)

# Given a valid parentheses string s, return the nesting depth of s. The nesting depth is the maximum number of nested parentheses.

# Example 1:

# Input: s = "(1+(2*3)+((8)/4))+1"

# Output: 3

# Explanation:

# Digit 8 is inside of 3 nested parentheses in the string.

class Solution:
    def maxDepth(self, s):
        depth = 0
        ans = 0

        for ch in s:
            if ch == '(':
                depth += 1
                ans = max(ans, depth)
            elif ch == ')':
                depth -= 1

        return ans

# You are given an integer array nums.

# Return the smallest index i such that the sum of the digits of nums[i] is equal to i.

# If no such index exists, return -1.

class Solution:
    def smallestIndex(self, nums):
        for i, num in enumerate(nums):
            if sum(map(int, str(num))) == i:
                return i
        return -1

# Given a string containing digits from 2-9 inclusive, return all possible letter combinations 
# that the number could represent. Return the answer in any order.

# A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.

class Solution:
    def letterCombinations(self, digits):
        mp = {
            '2': 'abc', '3': 'def', '4': 'ghi',
            '5': 'jkl', '6': 'mno', '7': 'pqrs',
            '8': 'tuv', '9': 'wxyz'
        }

        ans = []

        def backtrack(i, cur):
            if i == len(digits):
                ans.append(cur)
                return

            for ch in mp[digits[i]]:
                backtrack(i + 1, cur + ch)

        backtrack(0, "")
        return ans

# Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
# Example 1:
# Input: n = 3 Output: ["((()))","(()())","(())()","()(())","()()()"] 
# Example 2:
# Input: n = 1 Output: ["()"]
        
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result = []

        def backtrack(current: str, open_count: int, close_count: int) -> None:
            if len(current) == 2 * n:
                result.append(current)
                return

            if open_count < n:
                backtrack(current + "(", open_count + 1, close_count)

            if close_count < open_count:
                backtrack(current + ")", open_count, close_count + 1)

        backtrack("", 0, 0)
        return result

# Given a string containing just the characters '(' and ')', return the length of the longest valid (well-formed) parentheses substring.
# Example 1:

# Input: s = "(()"
# Output: 2
# Explanation: The longest valid parentheses substring is "()".

class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack = [-1]
        longest = 0

        for i, char in enumerate(s):
            if char == "(":
                stack.append(i)
            else:
                stack.pop()

                if not stack:
                    # This ')' can't be part of a valid substring.
                    stack.append(i)
                else:
                    longest = max(longest, i - stack[-1])

        return longest

# A parentheses string is valid if and only if:

# It is the empty string,
# It can be written as AB (A concatenated with B), where A and B are valid strings, or
# It can be written as (A), where A is a valid string.
# You are given a parentheses string s. In one move, you can insert a parenthesis at any position of the string.

# For example, if s = "()))", you can insert an opening parenthesis to be "(()))" or a closing parenthesis to be "())))".
# Return the minimum number of moves required to make s valid.

class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        balance = 0
        additions = 0

        for ch in s:
            if ch == '(':
                balance += 1
            else:
                if balance > 0:
                    balance -= 1
                else:
                    additions += 1

        return additions + balance

# A valid parentheses string is either empty "", "(" + A + ")", or A + B, where A and B are valid parentheses strings, and + represents string concatenation.

# For example, "", "()", "(())()", and "(()(()))" are all valid parentheses strings.
# A valid parentheses string s is primitive if it is nonempty, and there does not exist a way to split it into s = A + B, with A and B nonempty valid parentheses strings.

# Given a valid parentheses string s, consider its primitive decomposition: s = P1 + P2 + ... + Pk, where Pi are primitive valid parentheses strings.

# Return s after removing the outermost parentheses of every primitive string in the primitive decomposition of s.

 class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        ans = []
        depth = 0

        for ch in s:
            if ch == '(':
                depth += 1
                if depth > 1:
                    ans.append(ch)
            else:
                if depth > 1:
                    ans.append(ch)
                depth -= 1

        return ''.join(ans)

# You are given two positive 0-indexed integer arrays nums1 and nums2, both of length n.

# The sum of squared difference of arrays nums1 and nums2 is defined as the sum of (nums1[i] - nums2[i])2 for each 0 <= i < n.

# You are also given two positive integers k1 and k2. You can modify any of the elements of nums1 by +1 or -1 at most k1 times. Similarly, you can modify any of the elements of nums2 by +1 or -1 at most k2 times.

# Return the minimum sum of squared difference after modifying array nums1 at most k1 times and modifying array nums2 at most k2 times.

# Note: You are allowed to modify the array elements to become negative integers.

class Solution:
    def minSumSquareDiff(self, nums1, nums2, k1, k2):
        diff = [abs(a - b) for a, b in zip(nums1, nums2)]
        k = k1 + k2

        if sum(diff) <= k:
            return 0

        left, right = 0, max(diff)

        while left < right:
            mid = (left + right) // 2

            if sum(max(0, d - mid) for d in diff) <= k:
                right = mid
            else:
                left = mid + 1

        level = left
        remaining = k - sum(max(0, d - level) for d in diff)

        diff = [min(d, level) for d in diff]

        for i in range(len(diff)):
            if remaining == 0:
                break
            if diff[i] == level:
                diff[i] -= 1
                remaining -= 1

        return sum(d * d for d in diff)

# Given an array of non-negative integers arr, you are initially positioned at start index of the array. When you are at index i, 
# you can jump to i + arr[i] or i - arr[i], check if you can reach any index with value 0.

# Notice that you can not jump outside of the array at any time.

class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        visited = set()
        stack = [start]

        while stack:
            i = stack.pop()

            if arr[i] == 0:
                return True

            if i in visited:
                continue

            visited.add(i)

            if i + arr[i] < len(arr):
                stack.append(i + arr[i])

            if i - arr[i] >= 0:
                stack.append(i - arr[i])

        return False

# You are given a 0-indexed integer array nums and a target element target.

# A target index is an index i such that nums[i] == target.

# Return a list of the target indices of nums after sorting nums in non-decreasing order. If there are no target indices, return an empty list. The returned list must be sorted in increasing order.

class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        nums.sort()
        result = []

        for i in range(len(nums)):
            if nums[i] == target:
                result.append(i)

        return result

# Given two strings needle and haystack, return the index of the first occurrence of needle in haystack, or -1 if needle is not part of haystack.

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        return haystack.find(needle)

# You are given an integer array nums of length n, where nums is a permutation of the numbers in the range [0..n - 1].

# You may swap elements at indices i and j only if nums[i] AND nums[j] == k, where AND denotes the bitwise AND operation and k is a non-negative integer.

# Return the maximum value of k such that the array can be sorted in non-decreasing order using any number of such swaps. If nums is already sorted, return 0.

 class Solution:
    def sortPermutation(self, nums: List[int]) -> int:
        k = -1
        
        for i, val in enumerate(nums):
            if val != i:
                if k == -1:
                    k = val
                else:
                    k &= val
        
        return 0 if k == -1 else k

# Given head, the head of a linked list, determine if the linked list has a cycle in it.

# There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following
# the next pointer. Internally, pos is used to denote the index of the node that tail's next pointer is connected to. Note that pos is not passed as a parameter.

# Return true if there is a cycle in the linked list. Otherwise, return false.

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

# You are given a 2D integer array grid of size m * n.

# You start at the top-left cell (0, 0) and want to reach the bottom-right cell (m - 1, n - 1).

# At each step, you may move either right or down.

# The cost of a path is defined as the bitwise XOR of all the values in the cells along that path, including the start and end cells.

# Return the minimum possible XOR value among all valid paths from (0, 0) to (m - 1, n - 1).

from typing import List

class Solution:
    def minCost(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        dp = [[set() for _ in range(n)] for _ in range(m)]
        dp[0][0].add(grid[0][0])

        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue

                if i > 0:
                    for x in dp[i - 1][j]:
                        dp[i][j].add(x ^ grid[i][j])

                if j > 0:
                    for x in dp[i][j - 1]:
                        dp[i][j].add(x ^ grid[i][j])

        return min(dp[m - 1][n - 1])


 
# Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once. The relative order of the elements should be kept the same.

# Consider the number of unique elements in nums to be k​​​​​​​​​​​​​​. After removing duplicates, return the number of unique elements k.

# The first k elements of nums should contain the unique numbers in sorted order. The remaining elements beyond index k - 1 can be ignored.
       
class Solution:
    def removeDuplicates(self, nums):
        k = 1

        for i in range(1, len(nums)):
            if nums[i] != nums[k - 1]:
                nums[k] = nums[i]
                k += 1

        return k

# Given an integer array nums of size n, return the minimum number of moves required to make all array elements equal.

# In one move, you can increment n - 1 elements of the array by 1.

class Solution:
    def minMoves(self, nums: List[int]) -> int:
        minimum = min(nums)
        moves = 0

        for num in nums:
            moves += num - minimum

        return moves

# Given an integer array nums of size n, return the minimum number of moves required to make all array elements equal.

# In one move, you can increment or decrement an element of the array by 1.

class Solution:
    def minMoves2(self, nums: List[int]) -> int:
        nums.sort()
        median = nums[len(nums) // 2]

        moves = 0
        for num in nums:
            moves += abs(num - median)

        return moves

# You are given an integer array nums.

# In one move, you may increase the value of any single element nums[i] by 1.

# Return the minimum total number of moves required so that all elements in nums become equal.

class Solution:
    def minMoves(self, nums: list[int]) -> int:
        max_num = max(nums)
        moves = 0

        for num in nums:
            moves += max_num - num

        return moves

# Given two integer arrays arr1 and arr2, and the integer d, return the distance value between the two arrays.

# The distance value is defined as the number of elements arr1[i] such that there is not any element arr2[j] where |arr1[i]-arr2[j]| <= d.

class Solution:
    def findTheDistanceValue(self, arr1, arr2, d):
        count = 0

        for i in arr1:
            valid = True

            for j in arr2:
                if abs(i - j) <= d:
                    valid = False
                    break

            if valid:
                count += 1

        return count

# You are given a map of a server center, represented as a m * n integer matrix grid, where 1 means that on that cell there is a server and 0 means that it is no server. Two servers are said to communicate if they are on the same row or on the same column.

# Return the number of servers that communicate with any other server.


class Solution:
    def countServers(self, grid):
        m = len(grid)
        n = len(grid[0])
        ans = 0

    for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    row_count = sum(grid[i])
                    col_count = sum(grid[k][j] for k in range(m))

                    if row_count > 1 or col_count > 1:
                        ans += 1

        return ans
        
# Minimum Number of Changes to Make Binary String Beautiful

class Solution:
    def minChanges(self, s: str) -> int:
        count = 0

        for i in range(0, len(s), 2):
            if s[i] != s[i + 1]:
                count += 1

        return count


# Find the minimum possible difference between the maximum and minimum elements of an array after changing at most two elements.

class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        nums.sort()

        n = len(nums)

        return min(
            nums[n-1] - nums[2],
            nums[n-2] - nums[1],
            nums[n-3] - nums[0]
        )
# Find the maximum number of elements that can be selected to form a consecutive sequence by increasing each element by at most 1.

class Solution:
    def maxSelectedElements(self, nums: list[int]) -> int:
        nums.sort()
        dp = {}
        max_len = 0

        for num in nums:
            dp[num + 1] = dp.get(num, 0) + 1
            dp[num] = dp.get(num - 1, 0) + 1
            max_len = max(max_len, dp[num], dp[num + 1])

        return max_len

# Given a string s consisting of only the characters 'a' and 'b', return true if every 'a' appears before every 'b' in the string. Otherwise, return false.

class Solution:
    def checkString(self, s: str) -> bool:
        return "ba" not in s

# You are given a string s of length n consisting of lowercase English letters.
# Return the smallest index i such that s[i] == s[n - i - 1]. If no such index exists, return -1.

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i

        return -1

# You are given a 0-indexed 2D integer array pairs where pairs[i] = [starti, endi]. An arrangement of pairs is valid 
# if for every index i where 1 <= i < pairs.length, we have endi-1 == starti. Return any valid arrangement of pairs.

class Solution:
    def validArrangement(self, pairs):
        from collections import defaultdict

        graph = defaultdict(list)
        degree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        ans = []

        def dfs(node):
            while graph[node]:
                dfs(graph[node].pop())
            ans.append(node)

        dfs(start)

        ans.reverse()

        return [[ans[i], ans[i + 1]] for i in range(len(ans) - 1)]

# You are given a 0-indexed array nums that consists of n distinct positive integers. Apply m operations to this array,
# where in the ith operation you replace the number operations[i][0] with operations[i][1]. 

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {num: i for i, num in enumerate(nums)}

        for a, b in operations:
            i = pos.pop(a)
            nums[i] = b
            pos[b] = i

        return nums

# You are given an integer array nums.You must replace exactly one element in the array with any integer value in the range [-105, 105] (inclusive).
# After performing this single replacement, determine the maximum possible product of any three elements at distinct indices from the modified array.Return an integer denoting the maximum product achievable.

class Solution:
    def maxProduct(self, nums):
        nums.sort(key=abs, reverse=True)
        return 100000 * abs(nums[0]) * abs(nums[1])
