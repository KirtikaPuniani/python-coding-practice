#Cycle Sort
# Cycle Sort is an in-place sorting algorithm that minimizes the number of write operations by placing each element directly into its correct position. It is mainly used when write operations are costly, such as in 
# memory-constrained systems.

#cycle in arr[] = {2,4,5,1,3}

# Algorithm Steps:
#     1. Start from the first element and determine its correct position in the sorted array.
#     2. Place the element in its correct position. If this displaces another element, continue rotating the displaced elements until the cycle is complete.
#     3. Repeat for the next element not yet in its correct position.
#     4. Continue until the entire array is sorted.

