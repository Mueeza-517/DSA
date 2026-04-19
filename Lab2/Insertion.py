# -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 02:18:06 2025

@author: User
"""
import random
import time
import csv

def InsertionSort(array , start , end):
    for i in range(start + 1 , end + 1):
        key = array[i]
        j = i - 1
        while j >= start and array[j] > key:
            array[j + 1] = array[j]
            j-=1
        array[j + 1] = key
    return array
        
arr = [random.randint(0, 10000) for i in range(30000)]
start_time = time.time()
result = InsertionSort(arr, 0, len(arr) - 1)
end_time = time.time()
time_taken = end_time - start_time
print(f"Time taken: {time_taken:.2f} seconds")

# Save the sorted array to a CSV file
with open('SortedInsertionSort.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    for num in arr:
         writer.writerow([num])
print(result)