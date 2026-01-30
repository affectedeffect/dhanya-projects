#!/bin/env python3
import re
from collections import Counter

keyword = input()

file_path = "search.txt"
content = ''

try:
   with open(file_path, 'r') as file:
        content = file.read()
except FileNotFoundError:
	print(f"Error: The file '{file_path}' was not found.")
except Exception as e:
	print(f"An error has occured {e}")

match = re.search(keyword, content)

if match:
   words = content.split()
   count = {}
   for i in words:
       count[i] = count.get(i,0) + 1
   #print(count.keys())
   print(f"Match '{keyword}' was found '{count[keyword]}' times")
else:
   print("Match not found")
