

# Leetcode Problem: 20 - Valid Parentheses
# Approach 01: Stack + If-Else (Basic Approach)
"""
তোমাকে একটি String s দেওয়া হবে। এখানে শুধু তিন ধরনের brackets থাকতে পারে:
Opening	Closing
(	)
{	}
[	]

তোমাকে পরীক্ষা করতে হবে Brackets-গুলো সঠিকভাবে খোলা এবং বন্ধ হয়েছে কি না।

Valid হওয়ার ৩টি শর্ত:
1. প্রতিটি Opening Bracket-এর Closing Bracket থাকতে হবে।
2. একই ধরনের Bracket দিয়ে বন্ধ হতে হবে।
3. যে Bracket সর্বশেষে Open হয়েছে, সেটি সবার আগে Close হতে হবে।
তৃতীয় শর্তটি সবচেয়ে গুরুত্বপূর্ণ। এটিই Stack ব্যবহারের মূল কারণ।

"""
s = "([)]"
s = "()[]{}"

class Solution:
   def isValid(self, s: str)-> bool:
      stack = []

      for char in s:
         if char == '(' or char == '{' or char == '[':
            stack.append(char)

         elif char == ')':
            if not stack or stack[-1] != '(':
               return False
            stack.pop()

         elif char == '}':
            if not stack or stack[-1] != '{':
               return False
            stack.pop()

         elif char == ']':
            if not stack or stack[-1] != '[':
               return False
            stack.pop()

      return len(stack) == 0 

"""
String-এর Length = n।
Complexity	Explanation
Time	O(n)
Space	O(n)

Time Complexity: প্রতিটি Character সর্বোচ্চ একবার Stack-এ Push এবং একবার Pop হয়। তাই O(n)।
Space Complexity: Worst case-এ সবগুলো Character Opening Bracket হতে পারে। তাই Stack-এ nটি Element থাকতে পারে। O(n)।
"""

# Approach 02 — Stack + Dictionary
class Solution:
   def isValid(self, s: str) -> bool:
      stack = []
      mapping = {
         ')': '(',
         '}': '{',
         ']': '['
      }

      for char in s:
         if char in mapping:
            if not stack or stack[-1] != mapping[char]:
               return False

            stack.pop()
         else:
            stack.append(char)

      return not stack 






# What is a stack?
"""
A Stack is a linear data structure that follows the LIFO(Last In, Frist Out)
Stack এমন একটি Data Structure যেখানে সর্বশেষ যে element প্রবেশ করে, সেটি সবার আগে বের হয়।

ধরো, তুমি তিনটি Plate একটির উপরে আরেকটি রাখলে:
- প্রথমে Plate 1
- তারপর Plate 2
- সবশেষে Plate 3
এখন একটি Plate সরাতে চাইলে কোনটি আগে সরাতে হবে?

উত্তর: Plate 3।

এটাই LIFO।
2. LIFO — Last In, First Out
LIFO Example
1. Push(10)
   
   Stack = [10]
2. Push(20)
   
   Stack = [10, 20]
3. Push(30)
   
   Stack = [10, 20, 30]
4. Pop()
   
   30 বের হয়ে যাবে। Stack = [10, 20]
5. Pop()
   
   20 বের হয়ে যাবে। Stack = [10]

3. Stack Operations
Operation	কাজ
Push	নতুন element যোগ করা
Pop	Top element সরানো
Peek / Top	Top element দেখা
isEmpty	Stack খালি কি না দেখা
Size	Element সংখ্যা জানা

মনে রাখবে:
- append() → Push
- pop() → Remove Top
- stack[-1] → Peek
- len(stack) → Size
- not stack → isEmpty
5. Time Complexity
Operation	Time Complexity
Push	O(1) amortized
Pop	O(1)
Peek	O(1)
isEmpty	O(1)
Size	O(1)

6. Stack কোথায় ব্যবহার হয়?
বাস্তব Software Engineering-এ Stack-এর ব্যবহার:
1. Browser Back Button
2. Undo / Redo Operations
3. Function Call Stack
4. Parentheses Matching
5. Expression Evaluation
6. Depth First Search (DFS)
7. Backtracking
8. Monotonic Stack Problems

"""
# 4. Python Implementation
# Python-এ সাধারণত List ব্যবহার করে Stack তৈরি করা যায়।
stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)

# peek
print(stack[-1])

# pop
print(stack.pop())

print(stack)
