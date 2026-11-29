

"""
আমাদের একটি 2D Matrix (দুই-মাত্রিক Array) দেওয়া হয়েছে। 
আমাদের কাজ হলো target সংখ্যাটি Matrix-এর মধ্যে আছে কি না খুঁজে বের করা।
আমাদের Matrix-এর দুটি বৈশিষ্ট্য:
1. প্রতিটি Row ছোট থেকে বড় ক্রমে সাজানো (Sorted)।
2. পরবর্তী Row-এর প্রথম সংখ্যা আগের Row-এর শেষ সংখ্যার চেয়ে বড়।
অর্থাৎ Matrix-টি এমনভাবে সাজানো:
1   3   5   7
10  11  16  20
23  30  34  60

এটিকে এক লাইনে সাজালে:
[1, 3, 5, 7, 10, 11, 16, 20, 23, 30, 34, 60]

এটিও একটি Sorted Array!
- target = 3 হলে return True
- target = 13 হলে return False

"""
# Leetcode Problem: 74. Search a 2D Matrix
# 1. Approach 1 — Brute Force (Linear Search)
class Solution:
   def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
      for row in matrix:
         for num in row:
            if num == target:
               return True

      return False

"""
Complexity Analysis
- Time Complexity: O(m x n)
- Auxiliary Space Complexity: O(1)
এটি কাজ করে, কিন্তু সমস্যায় O(log(m x n)) চাওয়া হয়েছে। তাই আমাদের Binary Search ব্যবহার করতে হবে।

"""


class Solution:
   def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

      rows = len(matrix)
      cols = len(matrix[0])

      left = 0
      right = rows * cols - 1

      while left <= right:
         mid = (left + right) // 2

         row = mid // cols
         col = mid % cols

         value = matrix[row][col]

         if value == target:
            return True

         elif value < target:
            left = mid + 1

         else:
            right = mid - 1

      return False

"""
মনে রাখবে:
- matrix[row][col] দিয়ে 2D Matrix-এর নির্দিষ্ট Value পাওয়া যায়।
- প্রথম Index হলো Row, দ্বিতীয় Index হলো Column।
- Python-এ Index 0 থেকে শুরু হয়, 1 থেকে নয়।

Time: O(log(m x n))
Space: O(1)

Interview:
Since every row is sorted and the first element of each row is greater than the last element of the previous row, 
the entire matrix can be treated as a sorted one-dimensional array.
I apply Binary Search using the range from 0 to m * n - 1.
For each middle index, I convert it into a 2D position using row = mid // n and col = mid % n.
Then I compare the corresponding matrix element with the target and adjust the search boundaries.
This gives O(log(m * n)) time complexity and O(1) auxiliary space.

"""