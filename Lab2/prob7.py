# -*- coding: utf-8 -*-
"""
Created on Sat Sep 27 2025
"""

import time
import csv
from funcs import RandomArray
from Insertion import InsertionSort
from MergeSort import MergeSort

def measure_time(sort, data):
    array = data[:]
    start = time.time()
    sort(array, 0, len(array) - 1)
    return time.time() - start

with open("Nvalues.txt") as f:
    n_values = list(map(int, f.read().split()))

with open("RunTime.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["N", "InsertionSort_Time(s)", "MergeSort_Time(s)"])
    for n in n_values:
        data = RandomArray(n)
        insertion_time = measure_time(InsertionSort, data)
        merge_time = measure_time(MergeSort, data)
        writer.writerow([n, f"{insertion_time:.6f}", f"{merge_time:.6f}"])
        print(f"N={n} | InsertionSort={insertion_time:.6f}s | MergeSort={merge_time:.6f}s")

print("\nResults saved in RunTime.csv")
