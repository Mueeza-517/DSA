# -*- coding: utf-8 -*-
"""
Created on Sat Sep 27 06:32:05 2025

@author: User
"""

import random
import time
import csv

def randomArray(size):
    return [random.randint(0, 10000) for i in range(size)]

def bubbleSort(Arr , start , end):
  for i in range(start + 1 , end + 1):
      for j in range(len(Arr) - 1):
          if Arr[j] > Arr[j + 1]:
              Arr[j] , Arr[j + 1] = Arr[j + 1] , Arr[j]
  return Arr


Arr = randomArray(30000)
start_time = time.time()
bubbleSort(Arr, 0 , len(Arr) - 1)
end_time = time.time()
total_time = end_time - start_time 
print(f"Time taken {total_time:.2f} seconds")

with open('Bubblesort.scv' , 'w' , newline = '') as csvfile:
    writer = csv.writer(csvfile)
    for num in Arr:
        writer.writerow([num])