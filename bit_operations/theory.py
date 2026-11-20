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

Another concept is (NOT), it's flips all the bits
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

#Python integers have no fixed size. The mask is how you pretend you’re in a 32-bit world like C or Java, where the bit tricks behave as expected.
#To apply the mask

mask = 0xFFFFFFFF #this is 32 (1's) in python
number = 3
number = 3 & mask #this will make sure we converted the number into a 32 bit integer

#Another use case is for checking if a value is neg
0X7FFFFFFF #this value is all 1's except for the 1st bit which is a 0