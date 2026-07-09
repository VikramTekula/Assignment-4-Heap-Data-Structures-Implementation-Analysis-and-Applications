"""
Assignment 4:
Heap Data Structures: Implementation, Analysis, and Applications

This program implements:
1. Heapsort using Max Heap
2. Comparison with QuickSort and Merge Sort
3. Runtime analysis on different input distributions
"""

import random
import time
import matplotlib.pyplot as plt


# =====================================================
# MAX HEAP IMPLEMENTATION
# =====================================================

def heapify(arr, n, i):

    largest = i

    left = 2 * i + 1

    right = 2 * i + 2


    if left < n and arr[left] > arr[largest]:
        largest = left


    if right < n and arr[right] > arr[largest]:
        largest = right


    if largest != i:

        arr[i], arr[largest] = arr[largest], arr[i]

        heapify(arr, n, largest)



def build_max_heap(arr):

    n = len(arr)


    for i in range(
        n//2 - 1,
        -1,
        -1
    ):

        heapify(
            arr,
            n,
            i
        )



# =====================================================
# HEAPSORT
# =====================================================

def heapsort(arr):

    arr = arr.copy()

    n = len(arr)


    build_max_heap(arr)


    for i in range(
        n-1,
        0,
        -1
    ):

        arr[0], arr[i] = arr[i], arr[0]


        heapify(
            arr,
            i,
            0
        )


    return arr



# =====================================================
# QUICK SORT
# =====================================================

def quicksort(arr):

    if len(arr)<=1:

        return arr


    pivot = arr[len(arr)//2]


    left = [
        x for x in arr
        if x < pivot
    ]


    middle = [
        x for x in arr
        if x == pivot
    ]


    right = [
        x for x in arr
        if x > pivot
    ]


    return (
        quicksort(left)
        +
        middle
        +
        quicksort(right)
    )



# =====================================================
# MERGE SORT
# =====================================================

def merge_sort(arr):

    if len(arr)<=1:

        return arr


    middle = len(arr)//2


    left = merge_sort(
        arr[:middle]
    )


    right = merge_sort(
        arr[middle:]
    )


    result=[]


    i=j=0


    while i<len(left) and j<len(right):

        if left[i]<=right[j]:

            result.append(left[i])

            i+=1

        else:

            result.append(right[j])

            j+=1


    result.extend(left[i:])

    result.extend(right[j:])


    return result



# =====================================================
# DATA GENERATION
# =====================================================

def generate_dataset(size):

    return {

        "Random":
        [
            random.randint(
                1,
                100000
            )
            for _ in range(size)
        ],


        "Sorted":
        list(range(size)),


        "Reverse":
        list(
            range(
                size,
                0,
                -1
            )
        )

    }



# =====================================================
# TIME MEASUREMENT
# =====================================================

def measure_time(func,data):

    start=time.perf_counter()

    func(data)

    end=time.perf_counter()


    return end-start



# =====================================================
# EXPERIMENT
# =====================================================


sizes=[
    500,
    1000,
    2000,
    3000,
    4000
]


algorithms={

    "Heap Sort":heapsort,

    "Quick Sort":quicksort,

    "Merge Sort":merge_sort

}



results={}


for dataset in [

    "Random",
    "Sorted",
    "Reverse"

]:

    results[dataset]={}


    for algorithm in algorithms:

        results[dataset][algorithm]=[]



for size in sizes:


    datasets=generate_dataset(size)


    for name,data in datasets.items():


        for algorithm,function in algorithms.items():


            execution_time=measure_time(
                function,
                data
            )


            results[name][algorithm].append(
                execution_time
            )



# =====================================================
# VISUALIZATION
# =====================================================


for dataset in results:


    plt.figure(
        figsize=(8,5)
    )


    for algorithm in algorithms:


        plt.plot(

            sizes,

            results[dataset][algorithm],

            marker="o",

            label=algorithm

        )


    plt.title(
        f"Sorting Performance - {dataset} Data"
    )


    plt.xlabel(
        "Input Size"
    )


    plt.ylabel(
        "Execution Time(seconds)"
    )


    plt.legend()

    plt.grid()

    plt.show()
