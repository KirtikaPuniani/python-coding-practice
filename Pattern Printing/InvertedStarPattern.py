#Inverted Star Pattern

#Using for loop:
n = 5
for i in range(n, 0, -1):
    print((n - i) * ' ' + i * '*')
    
# Explanation:
#     range(n, 0, -1) loops backward from n down to 1.
#     (n - i) * ' ' adds the correct number of spaces before the stars to align the pattern.
#     i * '*' prints i stars for each line.




#Using while loop:
n = 5
i = n
while i > 0:
    print((n - i) * ' ' + i * '*')
    i -= 1
    
# Explanation:
#     Starts from i = n and decreases by 1 each time (i -= 1).
#     The number of spaces increases with each iteration, while the number of stars decreases.




#Using list comprehension:
n = 5
[print((n - i) * ' ' + i * '*') for i in range(n, 0, -1)]

#Explanation:
    #The list comprehension iterates from n down to 1 using range(n, 0, -1).
    #For each iteration, it prints spaces and stars in the required pattern.
    
    
    
    

#Using Recursion:
def pattern(n, space = 0):
    if n > 0:
        print(space * ' ' + n * '*')
        pattern(n - 1, space + 1)
pattern(5)

#Explanation:
    #"pattern" function prints n stars with leading spaces.
    #then recursively calls itself with one less star and one more space.