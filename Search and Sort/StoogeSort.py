#Stooge Sort Algorithm
#Stooge Sort is a recursive sorting algorithm. It is not efficient for large datasets, but it helps beginners understand recursion and divide-and-conquer techniques. Given an array of numbers, sort it in ascending order using 
#Stooge Sort.
# Example:
#     Input: arr = [2, 4, 5, 3, 1]
#     Output: arr = [1 2 3 4 5]


# How Stooge Sort Works:
#     1. Compare the first and last elements of the array. If the first element is greater, swap them.
#     2. If the array has more than two elements:
#         a. Recursively sort the first 2/3 of the array.
#         b. Recursively sort the last 2/3 of the array.
#         c. Recursively sort the first 2/3 again to confirm the middle elements are in place.




def stoogesort(arr, l, h):
    if l >= h:
        return

    if arr[l] > arr[h]:
        arr[l], arr[h] = arr[h], arr[l]
    if h - l + 1 > 2:
        t = (h - l + 1) // 3

        stoogesort(arr, l, h - t)
        stoogesort(arr, l + t, h)
        stoogesort(arr, l, h - t)

arr = [2, 4, 5, 3, 1]
stoogesort(arr, 0, len(arr) - 1)
print("Sorted array:", arr)