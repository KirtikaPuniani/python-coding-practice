#Double Sided Staircase Pattern


#Using nested for loop:
n = 10

for i in range(1, n + 1):
    k = i + 1 if i % 2 != 0 else i

    # Print spaces before stars
    for g in range(k, n):
        print(end=" ")

    # Print stars in each row
    for j in range(k):
        if j == k - 1:
            print(" * ")
        else:
            print(" * ", end=" ")

# Explanation:
#     for i in range(1, n + 1) controls the total number of rows.
#     k = i + 1 if i % 2 != 0 else i adjusts pattern alignment for odd and even rows.
#     for g in range(k, n) prints spaces before the stars.
#     for j in range(k) prints stars with proper spacing for each step.