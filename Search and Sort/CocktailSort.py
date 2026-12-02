#Cocktail Sort Algorithm
# Cocktail Sort is a variation of Bubble Sort that traverses the list in both directions alternately. While Bubble Sort only moves larger elements to the end in each pass, Cocktail Sort also moves smaller elements to the 
# beginning, improving efficiency in partially sorted arrays.

# How Cocktail Sort Works:
#     Forward Pass: Traverse the array from left to right. Swap adjacent elements if the left one is greater than the right. After this pass, the largest element moves to the end.
#     Backward Pass: Traverse from right to left. Swap adjacent elements if the right one is smaller. After this pass, the smallest element moves to the beginning.
#     Repeat: Continue both passes alternately until no swaps are needed.

def cocktailSort(arr):
    n = len(arr)
    swapped = True
    start = 0
    end = n - 1

    while swapped:
        swapped = False

        # Forward pass
        for i in range(start, end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True

        if not swapped:
            break

        swapped = False
        end -= 1

        # Backward pass
        for i in range(end - 1, start - 1, -1):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True

        start += 1

arr = [5, 1, 4, 2, 8, 0, 2]
cocktailSort(arr)
print(arr)
for i in range(len(arr)):
    print("%d" % arr[i], end=" ")