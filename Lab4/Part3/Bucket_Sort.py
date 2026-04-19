# -*- coding: utf-8 -*-
"""
Created on Thu Oct  9 13:58:59 2025

@author: User
"""

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def bucket_sort(arr, bucket_size=10):
    if not arr:
        return []
    min_v, max_v = min(arr), max(arr)
    bucket_count = ((max_v - min_v) // bucket_size) + 1
    buckets = [[] for _ in range(bucket_count)]
    for x in arr:
        idx = (x - min_v) // bucket_size
        buckets[idx].append(x)
    result = []
    for b in buckets:
        insertion_sort(b)
        result.extend(b)
    return result

a = [29, 25, 3, 49, 9, 37, 21, 43]
print(bucket_sort(a, bucket_size=10))
