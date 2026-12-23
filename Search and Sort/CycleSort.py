#Cycle Sort
# Cycle Sort is an in-place sorting algorithm that minimizes the number of write operations by placing each element directly into its correct position. It is mainly used when write operations are costly, such as in 
# memory-constrained systems.

#cycle in arr[] = {2,4,5,1,3}

# Algorithm Steps:
#     1. Start from the first element and determine its correct position in the sorted array.
#     2. Place the element in its correct position. If this displaces another element, continue rotating the displaced elements until the cycle is complete.
#     3. Repeat for the next element not yet in its correct position.
#     4. Continue until the entire array is sorted.

#Dry Run of the cycle sort
#initial array: [2, 4, 5, 1, 3]
#cycle start 0: item = 4
    #find correct position of 4: pos = 3
    #Swap 4 with arr[3] (2) -> [2, 3, 1, 4], item = 2
    #Find correct position of 2 -> pos = 1
    #Swap 2 with arr[1] (3) -> [3, 2, 1, 4], item = 3
    #Find correct position of 3 -> pos = 2
    #Swap 3 with arr[2] (1) -> [1, 2, 3, 4], item = 1
    #Find correct position of 1 -> pos = 0 (already in place, cycle ends)

#Array after Cycle 0: [1, 2, 3, 4]
    #Cycle Start 1: item = 2 -> already in correct position, skip
    #Cycle Start 2: item = 3 -> already in correct position, skip
    #Cycle Start 3: item = 4 -> already in correct position, skip

#Sorted Array: [1, 2, 3, 4]