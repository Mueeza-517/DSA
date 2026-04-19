# -*- coding: utf-8 -*-
"""
Created on Sat Sep 27 07:47:00 2025

@author: User
"""

import random
import time
import csv

def randomArray(size):
    return [random.randint(0, 10000) for i in range(size)]

def selectionSort(Arr , start , end):
     for i in range(len(Arr) - 1):
         min_index = i
         for j in range(i + 1 , len(Arr)):
             if Arr[j] < Arr[min_index]:
                 min_index = j
         Arr[i] , Arr[min_index] = Arr[min_index] , Arr[i]
     return Arr


Arr = randomArray(30000)
start_time = time.time()
selectionSort(Arr, 0 , len(Arr) - 1)
end_time = time.time()
total_time = end_time - start_time 
print(f"Time taken {total_time:.2f} seconds")

with open('Selectionsort.csv' , 'w' , newline = '') as csvfile:
    writer = csv.writer(csvfile)
    for num in Arr:
        writer.writerow([num])