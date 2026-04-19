# -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 02:50:43 2025

@author: User
"""



import random
import time
import csv

def RandomArray(size):
    return [random.randint(0, 10000) for _ in range(size)]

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

def HybridMergeSort(array, start, end, n=100):
    if end - start + 1 <= n:
        array[start:end + 1] = sorted(array[start:end + 1])
    else:
        mid = (start + end) // 2
        HybridMergeSort(array, start, mid, n)
        HybridMergeSort(array, mid + 1, end, n)
        Merge(array, start, mid, end)

array = RandomArray(30000)
start_time = time.time()
HybridMergeSort(array, 0, len(array) - 1)
end_time = time.time()
time_taken = end_time - start_time
print(f"Time taken: {time_taken:.2f} seconds")

with open('SortedHybridSort.csv', 'w', newline='') as csvfile:
 writer = csv.writer(csvfile)
 for num in array:
    writer.writerow([num])
