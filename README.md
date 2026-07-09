# Heap Data Structures: Implementation, Analysis, and Applications


## Overview

This project implements heap-based algorithms and evaluates their performance.

The assignment covers:

- Heap construction
- Max Heap implementation
- Heapsort algorithm
- Sorting algorithm comparison
- Binary heap priority queue
- Task scheduling simulation


## Repository Contents


### heapsort_analysis.py

This file implements:

- Max Heap
- Heapify operation
- Heap construction
- Heapsort
- QuickSort
- Merge Sort
- Runtime comparison
- Performance visualization


### priority_queue_scheduler.py

This file implements:

- Binary heap priority queue
- Task class
- Insert operation
- Extract maximum operation
- Increase priority operation
- Empty checking
- Scheduling simulation


## Installation

Install required libraries:

```

pip install -r requirements.txt

```


## Running the Programs


Run sorting analysis:

```

python heapsort_analysis.py

```


Run priority queue simulation:

```

python priority_queue_scheduler.py

```


## Algorithm Complexity


### Heapsort

Worst Case:

O(n log n)


Average Case:

O(n log n)


Best Case:

O(n log n)


Space Complexity:

O(1)


### Priority Queue


Insert:

O(log n)


Extract Maximum:

O(log n)


Increase Key:

O(log n)


Check Empty:

O(1)



## Design Decisions


The binary heap was implemented using a Python list because arrays provide efficient memory usage and direct index relationships.

The priority queue uses a max heap because tasks with higher priority should execute before lower priority tasks.


## Expected Findings


Heapsort provides consistent O(n log n) performance regardless of input distribution.

QuickSort may perform better on average but can degrade on unfavorable input arrangements.

Merge Sort provides stable O(n log n) performance but requires additional memory.

The priority queue efficiently manages scheduling by always returning the highest priority task first.

