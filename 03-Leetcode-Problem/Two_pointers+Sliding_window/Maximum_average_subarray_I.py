
"""
তোমাকে একটি Integer Array nums এবং একটি Integer k দেওয়া হয়েছে।

তোমার কাজ হলো:
- পরপর (Contiguous) ঠিক k সংখ্যার একটি Subarray খুঁজে বের করা।
- সব সম্ভাব্য Subarray-এর Average বের করা।
- যেটির Average সবচেয়ে বেশি, সেটি Return করা।

Array-এর Length = 6

যেহেতু k = 4, তাই মোট সম্ভাব্য Subarray: 6 - 4 + 1 = 3

তিনটি Subarray:
[1, 12, -5, -6][12, -5, -6, 50][-5, -6, 50, 3]

এখন প্রতিটির Sum বের করতে হবে।

"""
# Leetcode Problem: 643. Maximum Average Subarray I
# Approach 01: Brute Force (Nested Loop)
nums = [1, 12, -5, -6, 50, 3]
k = 4

class Solution:
   def findMaxAverage(self, nums: list[int], k: int)-> float:

      max_sum = float('-inf')

      for i in range(len(nums) - k + 1):
         current_sum = 0

         for j in range(i, i+k):
            current_sum += nums[j]

         max_sum = max(max_sum, current_sum)
         
      return max_sum / k 

# Time Complexity: O(n x k)
# Space Complexity: O(1)
"""
কিন্তু একটু চিন্তা করো!

প্রথম Subarray:
[1, 12, -5, -6]

দ্বিতীয় Subarray:
[12, -5, -6, 50]

দেখো, দুই Subarray-এর মধ্যে 12, -5, -6 একই আছে।

তাহলে একই Number-গুলো আবার যোগ করার দরকার কী?
এখান থেকেই আসে Sliding Window।
"""


# Approach 02 — Sliding Window (Optimized)
nums = [1, 12, -5, -6, 50, 3]
k = 4
class Solution:
   def findMaxAverage(self, nums: list[int], k: int)-> float:
      window_sum = sum(nums[:k])

      max_sum = window_sum

      for i in range(k, len(nums)):

         window_sum += nums[i] - nums[i-k]
         # window_sum = window_sum + nums[i] + nums[i-k]
         #            = 2 + 50 - 1

         max_sum = max(max_sum, window_sum)

      return max_sum / k 

"""
Time Complexity Comparison
ধরা যাক n = 100,000 এবং k = 50,000।

Brute Force-এর আনুমানিক inner-loop operations (worst case)
5 Billion

Sliding Window-এর আনুমানিক operations-এর order: 100,000

"""