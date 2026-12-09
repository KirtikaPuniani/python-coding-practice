#Brick Sort / Odd-Even Sort Algorithm

# Given an array of integers, the task is to sort the elements in ascending order using Odd-Even Sort, also known as Brick Sort. This algorithm repeatedly performs two passes over the list one comparing adjacent odd-indexed pairs and the other comparing even-indexed pairs until the entire list becomes sorted.

# For Example:
#     Input: [34, 2, 10, -9]
#     Output: [-9, 2, 10, 34]
#     Explanation: The algorithm alternates between odd and even phases, comparing and swapping elements in each phase until the array is sorted.


# Algorithm Steps:
#     1. Start with an unsorted array.
#     2. Perform an odd phase, where each odd-indexed element is compared with the next one and swapped if needed.
#     3. Perform an even phase, where even-indexed elements are compared with the next one and swapped if needed.
#     4. Repeat the odd and even phases alternately until no swaps are needed.
#     5. The array becomes fully sorted when both passes make no swaps.
