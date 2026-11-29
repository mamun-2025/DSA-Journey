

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


