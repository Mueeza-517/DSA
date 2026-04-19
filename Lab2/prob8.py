# -*- coding: utf-8 -*-
"""
Created on Sat Sep 27 22:59:54 2025

@author: User
"""

import time
from funcs import ShuffleArray
from Insertion import InsertionSort
from MergeSort import MergeSort

def measure_time(sort , data):
   array = data[:]
   start = time.time()
   sort(array , 0 , len(array) - 1)
   return time.time() - start

with open("words.txt") as f:
    words = f.read().split()

print("Original array timings:")
print("InsertionSort:", measure_time(InsertionSort, words))
print("MergeSort    :", measure_time(MergeSort, words))

ShuffleArray(words)
print("\nShuffled array timings:")
print("InsertionSort:", measure_time(InsertionSort, words))
print("MergeSort    :", measure_time(MergeSort, words))

print("\nObservation:")
print("MergeSort remains fast in both cases.")
