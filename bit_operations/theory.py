"""
Reference -> https://neetcode.io/courses/dsa-for-beginners/34

Bit is the most fundamental value that computers understand. 0 or 1.

Truth Tables
AND
0 & 0 = 0 
0 & 1 = 0
1 & 0 = 0
1 & 1 = 1

OR

0 | 0 = 0
0 | 1 = 1
1 | 0 = 1
1 | 1 = 1

XOR (Exclusive OR) (pretty much the same as OR, but if both are same values then it is 0

0 ^ 0 = 0
0 ^ 1 = 1
1 ^ 0 = 1
1 ^ 1 = 0

Another concept is understanding negation (NOT)
~1 = 0
~0 = 1

Bit Shifting

In BASE 10 number system if we shift bits to the left

for example: 
    762 << 7620 (we observe that we are multiplying by 10) and similarly if we bit shift to right, we observe that we are diving by 10

The same is true for binary numbers as well, however as binary system is BASE 2. If we bit shit to left the value is multiplied by 2 and if we bit shift to right the value is divided by 2 

Note: To convert a 32-bit integer value to a binary, repeatedly divide it by 2 and the reminder is your bit, save them in reverse order 
"""

#Problem -> Counting no of bits

def count_bits(n):
    count = 0

    while n > 0:
        if n & 1 == 1:
            count += 1
        n = n >> 1

    return count


print(count_bits(3))