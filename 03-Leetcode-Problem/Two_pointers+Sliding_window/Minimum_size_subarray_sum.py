

"""
তোমাকে দেওয়া হয়েছে:
- target = একটি নির্দিষ্ট Sum।
- nums = Positive Integers-এর একটি Array।
তোমার কাজ হলো এমন একটি Contiguous Subarray খুঁজে বের করা, যার Sum target-এর সমান অথবা তার চেয়ে বেশি।

এর মধ্যে সবচেয়ে কম Length-এর Subarray Return করতে হবে।

যদি এমন কোনো Subarray না পাওয়া যায়, তাহলে 0 Return করতে হবে।

"""
nums = [2, 3, 1, 2, 4, 3]
target = 7

# Leetcode Problem: 209. Minimum Size Subarray Sum
# Approach 01 — Brute Force (Nested Loop)
class Solution:
   def minSubArrayLen(self, target: int, nums: list[int])-> int:
      n = len(nums)
      min_length = float('inf')

      for i in range(n):
         current_sum = 0

         for j in range(i, n):
            current_sum += nums[j]

            if current_sum >= target:

               length = j - i + 1 
               min_length = min(min_length, length)

      if min_length == float('inf'):
         return 0

      return min_length

# Time: O(n^2)
# Space: O(1)


"""
Sliding Window কী?
Sliding Window অর্থ হলো একটি নির্দিষ্ট Range বা Window-এর মধ্যে Array-এর কিছু Element রাখা।
"""
# Approach 02 — Sliding Window (Optimal)
class Solution: 
   def minSubarrayLen(self, target: int, nums: list[int]) -> int:

      left = 0
      current_sum = 0
      min_length = float('inf')

      for right in range(len(nums)):
         current_sum += nums[right]

         while current_sum >= target:
            length = right - left + 1

            min_length = min(min_length, length)

            current_sum -= nums[left]

            left += 1

      if min_length == float('inf'):
         return 0

      return min_length

   
"""

Sliding Window কেন O(n)?

কারণ:
- right কখনো পিছনে যায় না।
- left কখনো পিছনে যায় না।
- প্রতিটি Pointer সর্বোচ্চ n বার সামনে যায়।
তাই মোট কাজ Linear Time।

Time: O(n)
Space: O(1)

Interview:
I will use the sliding window technique.
I will maintain two pointers: left and right.
I will expand the window by moving the right pointer
and adding elements to the current sum.
When the sum becomes greater than or equal to the target, 
I will update the minimum length.
Then I will shirnk the window by moving the left pointer.
I will repeat this process to find the minimum length.
This problem's is time complexity is O(n) and space complexity is O(1). 

"""