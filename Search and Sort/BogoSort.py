#Bogo Sort or Permutation Sort

# BogoSort, also known as Permutation Sort, Stupid Sort, Slow Sort, Shotgun Sort, or Monkey Sort, is a highly inefficient sorting algorithm based on the generate-and-test paradigm. It repeatedly shuffles the elements of the 
# list until it becomes sorted.
# 1. Start with an unsorted list of elements.
# 2. Repeatedly shuffle the list randomly.
# 3. After each shuffle, check if the list is sorted.
# 4. Stop when the list becomes sorted.

import random
def bogoSort(arr):
    while True:
        sorted_flag = True
        for i in range(len(arr) - 1):
            if arr[i] > arr[i + 1]:
                sorted_flag = False
                break
        if sorted_flag:
            break
    
        n = len(arr)
        for i in range(n):
            j = random.randint(0, n - 1)
            arr[i], arr[j] = arr[j], arr[i]

arr = [34, 2, 10, -9]
bogoSort(arr)
print("Sorted array:", arr)

# Explanation:
#     while True: keeps the process running until the list becomes sorted.
#     The inner loop checks if each element is ≤ the next.
#     If not sorted, it shuffles the array using random swaps.
#     The loop stops once the array becomes sorted.





#BogoSort - Using Built-in Functions
import random

def bogo_sort(arr):
    while arr != sorted(arr):
        random.shuffle(arr)

arr = [3, 2, 4, 1, 0, 5]
bogo_sort(arr)
print("Sorted array:", *arr)

# Explanation:
#     random.shuffle(arr): randomly rearranges elements.
#     sorted(arr): returns a sorted copy for comparison.
#     The process repeats until both lists match.






