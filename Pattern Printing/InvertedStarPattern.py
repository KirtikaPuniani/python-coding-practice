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