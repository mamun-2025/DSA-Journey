

# Leetcode Problem: 3. Longest Substring Without Repeating Characters

s = "abcabcbb"
# Approach 1: Brute Force 

class Solution:
   def lengthOfLongestSubstring(self, s: str)-> int:
      max_length = 0

      for i in range(len(s)):
         seen = set()

         for j in range(i, len(s)):
            if s[j] in seen:
               break

            seen.add(s[j])

            length = j - i + 1

            max_length = max(max_length, length)

      return max_length


# Approach 02 — Sliding Window + Set (Optimal)
"""
আমরা দুটি Pointer ব্যবহার করব:
- left — Window-এর Starting Index।
- right — Window-এর Ending Index।
আর একটি Set ব্যবহার করব:

- seen — বর্তমান Window-এর Unique Characters রাখবে।

আমাদের Strategy:
1. right Pointer সামনে এগিয়ে Character নেবে।
2. Character যদি Set-এ না থাকে, তাহলে Set-এ যোগ করবে।
3. Character যদি আগে থেকেই Set-এ থাকে, তাহলে left সরিয়ে Duplicate Character বাদ দেবে।
4. প্রতিবার Valid Window-এর Length হিসাব করবে।
5. Maximum Length Update করবে।
"""
class Solution:
   def lengthOfLongestSubstring(self, s: str)-> int:
      left = 0
      seen = set()
      max_length = 0

      for right in range(len(s)):

         while s[right] in seen:

            seen.remove(s[left])
            left += 1 

         seen.add(s[right])

         length = right - left + 1

         max_length = max(max_length, length)

      return max_length

"""
এটি Interview-তে খুব গুরুত্বপূর্ণ প্রশ্ন।

তোমার মনে হতে পারে:
for right in range(len(s)):

এর ভিতরে আবার:
while s[right] in seen:

তাহলে কি O(n²)?

না!

কারণ:
- right Pointer কখনো পিছনে যায় না।
- left Pointer কখনো পিছনে যায় না।
- প্রতিটি Character সর্বোচ্চ একবার Set-এ Add হয়।
- প্রতিটি Character সর্বোচ্চ একবার Set থেকে Remove হয়।
তাই সব মিলিয়ে Linear Operations হয়।

Time Complexity: O(n)

Space Complexity: O(min(n, character set size))

কারণ Set-এ সর্বোচ্চ বর্তমান Window-এর Unique Characters থাকবে।

Interview:
I will use sliding window technique with a set.
I will maintain two pointers: left and right.
The right pointer expands the window by adding new characters.
If a duplicate character if found, I will remove the left pointer
and remove characters from the Set until the duplicate is removed.
Then I will calculate the current window length and update the maximum length.
Finally, I will return the maximum length.

"""