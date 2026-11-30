

# Leetcode Problem: 167. Two Sum II - Input Array Is Sorted
# Approach 1 — Brute Force
numbers = [2, 7, 11, 15]
target = 9

class Solution: 
   def twoSum(self, numbers: list[int], target: int) -> list[int]:
      n = len(numbers)

      for i in range(n):
         for j in range(i+1, n):
            if numbers[i] + numbers[j] == target:
               return [i+1, j+1]

      return []

"""
Complexity:
- Time Complexity:(O(n^2)
- Auxiliary Space: O(1)
এটি কাজ করে, কিন্তু Array Sorted থাকার সুবিধা আমরা ব্যবহার করছি না। এখন Optimal Approach শিখি।

"""


# Approach 2 — Optimal Solution (Two Pointers)
numbers = [2, 7, 11, 15]
target = 9

class Solution:
   def twoSum(self, numbers: list[int], target: int) -> list[int]:
      left = 0
      right = len(numbers) - 1

      while left < right:
         total = numbers[left] + numbers[right]

         if total == target:
            return [left + 1, right + 1]

         elif total < target:
            left += 1 

         else:
            right -= 1

      return []

"""
Complexity	Result	Explanation
Time Complexity	O(n)	প্রতিটি Pointer সর্বোচ্চ একবার করে Array-এর মধ্য দিয়ে এগোয়
Auxiliary Space	O(1)	শুধু left, right, total Variable ব্যবহার করছি

Problem-এ বলা হয়েছে:
Your solution must use only constant extra space.
আমাদের Solution এই শর্ত পূরণ করছে। কারণ আমরা নতুন Array, Dictionary বা Set তৈরি করছি না।

Interview:
Since the input array is already sorted, I can use two pointers technique.
I intialize one pointer at the beginning and another pointer at the end of the array.
Then I calculate the sum of the two pointed elements.
If the sum is smaller than the target, I move the left pointer forward to get a larger value.
If the sum is greater than the target, I mvoe the right pointer backward to get a smaller value.
This approach takes O(n) time and O(1) extra space.

"""