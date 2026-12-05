
"""
দুটি Vertical Line নির্বাচন করে এমন একটি Container তৈরি করা, যেটি সর্বোচ্চ পরিমাণ পানি ধরে রাখতে পারে।

এখানে শুধু দুইটি Line-এর Height দেখলে হবে না। আমাদের দুটি বিষয় বিবেচনা করতে হবে:
1. দুই Line-এর মধ্যকার Distance (প্রস্থ)।
2. দুই Line-এর মধ্যে ছোট Height (উচ্চতা)।

Water Container-এর Formula
এই Problem-এর সবচেয়ে গুরুত্বপূর্ণ Formula:
Area = Width x Height

যেখানে:
Width = right - left

এবং:
Height = min(height[left], height[right])


সুতরাং সম্পূর্ণ Formula:
Area = (right-left) x min(height[left],height[right])

অর্থাৎ দুটি Line-এর মধ্যে ছোট Height-টিই পানির উচ্চতা নির্ধারণ করবে।

"""
# Leetcode Problem: 11. Container With Most Water
# Approach 1: Brute Force (Nested Loop)
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]

class Solution:
   def maxArea(self, height: list[int]) -> int:
      max_area = 0
      n = len(height)

      for left in range(n): # এর কাজ হলো Array-এর প্রতিটি Index-কে একবার করে left হিসেবে নির্বাচন করা।
         for right in range(left + 1, n): # এর কাজ হলো বর্তমান left-এর পরের সব Index-কে right হিসেবে নির্বাচন করা।

            width = right - left 
            h = min(height[left], height[right])

            area = width * h 
            max_area = max(max_area, area)

      return max_area

"""
এই Code-এ মোট কতবার Pair পরীক্ষা হয়?
আমাদের Array-তে 9টি Element আছে।

Pair তৈরি হয়:
- left = 0 হলে 8টি Pair
- left = 1 হলে 7টি Pair
- left = 2 হলে 6টি Pair
- left = 3 হলে 5টি Pair
- left = 4 হলে 4টি Pair
- left = 5 হলে 3টি Pair
- left = 6 হলে 2টি Pair
- left = 7 হলে 1টি Pair
- left = 8 হলে 0টি Pair

মোট: 8+7+6+5+4+3+2+1=36

অর্থাৎ আমাদের Brute Force Algorithm মোট 36টি Pair পরীক্ষা করেছে।

সাধারণভাবে Pair-এর সংখ্যা:
n(n-1)/2

তাই Time Complexity: O(n^2)

Auxiliary Space: O(1)

কারণ আমরা শুধু কয়েকটি Variable ব্যবহার করছি।

"""
   
# Approach 2: Optimal Solution(Two Pointers)
class Solution:
   def maxArea(self, height: list[int]) -> int:

      left = 0
      right = len(height) - 1

      max_area = 0

      while left < right:

         width = right - left 

         h = min(height[left], height[right])

         area = width * h 

         max_area = max(max_area, area)

         if height[left] < height[right]:
            left += 1

         else:
            right -= 1

      return max_area

"""
ধরো:
height[left] = 8
height[right] = 3

এখন Width হলো 6 এবং Area হলো:
6 x 3 = 18

এখন যদি আমরা বড় দেয়াল অর্থাৎ 8-কে সরাই, তাহলে Width আরও কমবে এবং ছোট দেয়াল 3 একই থাকবে। ফলে Area বাড়ার কোনো সম্ভাবনা নেই।
কিন্তু ছোট দেয়াল 3-কে সরালে সামনে আরও বড় দেয়াল পাওয়ার সম্ভাবনা থাকে। তখন Width কমলেও Height বাড়তে পারে এবং Area বাড়তে পারে।

এই কারণেই Algorithm ছোট দেয়ালটিকে সরায়।
এটাই Two Pointers Approach-এর মূল যুক্তি।

Brute Force: 36টি pair পরীক্ষা করে।
Two Pointers: 8টি iteration করে।

Time complexity = O(n)
Space Complexity = O(1)

Interview:
I use two pointers techniqe, initializing one pointer at the beginning
and another pointer at the end of the array.

At each step, I calculate the width between the two pointers and multiplying it 
by the minimum of their heights to get the container area.

I update the maximum area whenever I find a larger value.
Then I move the pointer with smaller height inward because the shorter line limits the water level.
Moving the taller line cannot produce a larger area with the same shorter line, since the width would decrease.

I repeat this process until the two pointers meet.
The time complexity is O(n), and the auxiliary space complexity is O(1).

"""
