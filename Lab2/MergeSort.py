   # -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 02:40:07 2025

@author: User
"""

import random
import time
import csv

def RandomArray(size):
    return [random.randint(0, 10000) for i in range(size)]

def Merge(array, p, q, r):
    left = array[p:q + 1]
    right = array[q + 1:r + 1]
    i = j = 0
    k = p
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            array[k] = left[i]
            i += 1
        else:
            array[k] = right[j]
            j += 1
        k += 1
    while i < len(left):
        array[k] = left[i]
        i += 1
        k += 1
    while j < len(right):
        array[k] = right[j] 
        j += 1
        k += 1

def MergeSort(array, start, end):
    if start < end:
        mid = (start + end) // 2
        MergeSort(array, start, mid)
        MergeSort(array, mid + 1, end)
        Merge(array, start, mid, end)

array = RandomArray(30000)

start_time = time.time()
sort = MergeSort(array, 0, len(array) - 1)
end_time = time.time()

time_taken = end_time - start_time
print(f"Time taken: {time_taken:.2f} seconds")

with open('SortedMergeSort.csv', 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        for num in array:
            writer.writerow([num])